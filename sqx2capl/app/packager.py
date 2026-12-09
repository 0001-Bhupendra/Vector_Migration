"""
packager.py - one call that builds everything a CANoe configuration needs for one project.

    build_package(project, sqx_files, out_root)   ->   <out_root>/<project>/
        lib/         the CAPL library (copy of sqx2capl/capl_lib)
        generated/   Gen_Signals.cin (signal table) and Sysvars_<project>.vsysvar (simulated I/O)
        tests/       one .can per .sqx
        conversion_report.txt

Both the command line (cli.py) and the window (sqx2capl_gui.py) call this module, so they always give
the same result. The steps, in order:

    1. read the .sqx files
    2. bindings.csv   : merge new labels into it (real targets you typed are kept)
    3. parameters.csv : add the Wait_Param parameters that are used and have no value yet
    4. Gen_Signals.cin, .vsysvar, library copy
    5. convert every .sqx (a broken file is reported, the others still convert)
    6. conversion_report.txt, xcp_report.txt
"""

import csv
import shutil
from dataclasses import dataclass, field
from pathlib import Path

import bindings
import parameters
import signal_table
import sysvars
from capl_writer import render
from converter import convert_sequence
from dtc_table import DtcTable
from label_table import LabelTable
from report import SequenceReport
from sqx_reader import read_sequence

TOOL_ROOT = Path(__file__).resolve().parent.parent
LIB_DIR = TOOL_ROOT / "capl_lib"
DEFAULT_OUT = TOOL_ROOT / "output"


@dataclass
class BuildResult:
    out_dir: Path
    tests: list = field(default_factory=list)       # written .can files
    failed: list = field(default_factory=list)      # (file name, error text)
    reports: list = field(default_factory=list)
    text: str = ""                                  # content of conversion_report.txt

    @property
    def manual(self):
        return sum(len(r.manual_items) for r in self.reports)


# ---------------------------------------------------------------------------------- helpers
def _walk(blocks):
    for b in blocks:
        yield b
        yield from _walk(b.children)


def wait_param_names(seq):
    """Parameters of the enabled Wait_Param blocks of a sequence."""
    return [b.param("Parameter") for b in _walk(seq.test_blocks)
            if b.enabled and b.kind == "Wait_Param" and b.param("Parameter")]


def read_label_rows(project):
    with open(project.label_map, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f, delimiter=";"))


def refresh_bindings(project):
    """Merge label_map.csv into bindings.csv and save it. Returns (label rows, bindings rows)."""
    label_rows = read_label_rows(project)
    rows = bindings.merge(label_rows, bindings.load(project.bindings))
    bindings.save(project.bindings, rows)
    return label_rows, rows


def write_text(path, text, encoding="utf-8"):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding=encoding, errors="replace", newline="\r\n")


def xcp_report_text(project, label_rows, params):
    """Which ECU values (XCP) exist, which do not, and which parameters need a value."""
    xcp = [r for r in label_rows if r["kind"] == "XCP"]
    none = [r for r in label_rows if r["kind"] == "NONE"]
    out = [f"ECU variables (XCP) and missing sources - project {project.name}", "=" * 66, ""]
    out.append("A. ECU variables mapped to an A2L measurement (confirm the name, then bind it in bindings.csv)")
    out += [f"   {r['label']:32s} -> {r['target']}   [{r['status']}]" for r in xcp] or ["   (none)"]
    out += ["", "B. Labels WITHOUT a source on this project (the test lines are commented out / fail)"]
    out += [f"   {r['label']:48s} used {r['uses']:>3s}x  {r['status']}: {r['note']}" for r in none] or ["   (none)"]
    out += ["", "C. ECU parameters read by Wait_Param (no A2L source: the value must be entered in ms)"]
    names = sorted(set(params.names))
    out += [f"   {n:40s} {'= ' + format(params.values[n], 'g') + ' ms' if n in params.values else 'VALUE MISSING'}"
            for n in names] or ["   (none)"]
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------------------------- main
def build_package(project, sqx_files, out_root=DEFAULT_OUT, log=print):
    """Build the whole package. `log` receives progress lines (print, or a GUI log function)."""
    out_dir = Path(out_root) / project.name
    lib_out, gen_out, test_out = out_dir / "lib", out_dir / "generated", out_dir / "tests"
    for d in (lib_out, gen_out, test_out):
        d.mkdir(parents=True, exist_ok=True)
    result = BuildResult(out_dir)

    # 1. read
    sequences = []
    for path in map(Path, sqx_files):
        try:
            sequences.append((path, read_sequence(path)))
        except Exception as e:                      # damaged / foreign file: report it, keep going
            result.failed.append((path.name, f"cannot read: {e}"))
            log(f"ERROR  {path.name}: cannot read ({e})")
    if not sequences:
        log("nothing to convert")
        return result

    # 2. bindings
    label_rows, bind_rows = refresh_bindings(project)
    log(f"bindings.csv: {len(bind_rows)} non-bus labels, modes {project.modes}")

    # 3. parameters
    names = sorted({n for _, seq in sequences for n in wait_param_names(seq)})
    for n in parameters.add_missing(project.parameters, names):
        log(f"parameters.csv: added '{n}' - enter its value in ms")
    params = parameters.Parameters(project.parameters)

    # 4. library, signal table, simulated system variables
    for lib_file in sorted(LIB_DIR.glob("*.cin")):
        shutil.copy2(lib_file, lib_out / lib_file.name)
    sources = [f"project {project.title}", "label_map.csv / bindings.csv / dtc_table.csv / parameters.csv"]
    by_label = {r["label"]: r for r in bind_rows}
    write_text(gen_out / "Gen_Signals.cin",
               signal_table.emit(label_rows, by_label, project.name, project.modes, sources), "cp1252")
    xml, count = sysvars.render(bind_rows, start_zero=project.data.get("profile", {}).get("proxy", []))
    write_text(gen_out / f"Sysvars_{project.name}.vsysvar", xml)
    log(f"library, Gen_Signals.cin and Sysvars_{project.name}.vsysvar written ({count} simulated variables)")

    # 5. convert
    labels = LabelTable(project.label_map, project.name)
    dtcs = DtcTable(project.dtc_table)
    for path, seq in sequences:
        try:
            report = SequenceReport(seq.title, path.name)
            for module in convert_sequence(seq, labels, project.name, report, dtcs, params):
                text = render(module, len(report.commented_items), len(report.manual_items))
                target = test_out / f"{module.file_stem}.can"
                write_text(target, text, "cp1252")
                result.tests.append(target)
            result.reports.append(report)
            log(f"OK     {path.name}  ->  {len(report.manual_items)} manual, {len(report.commented_items)} commented out")
        except Exception as e:
            result.failed.append((path.name, f"conversion failed: {e}"))
            log(f"ERROR  {path.name}: conversion failed ({e})")

    # 6. reports
    reports = result.reports
    head = (f"Project {project.name}: {len(reports)} sequence(s) converted, {len(result.failed)} failed, "
            f"{sum(r.converted_count for r in reports)} statements converted, "
            f"{sum(len(r.disabled_items) for r in reports)} disabled in source, "
            f"{sum(len(r.commented_items) for r in reports)} commented out, {result.manual} need manual work")
    lines = [head, ""]
    lines.append("Bindings (kind: bound to a real target / total, active mode)")
    for name, (total, bound, mode) in bindings.summary(bind_rows, project.modes).items():
        lines.append(f"  {name:4s} {bound:3d} / {total:3d}   mode {mode}")
    if labels.missing:
        lines += ["", "Labels asked for by the tests that have no source on this project"]
        lines += [f"  {k}: {v}" for k, v in sorted(labels.missing.items())]
    open_params = [n for n in names if params.value_ms(n) is None]
    if open_params:
        lines += ["", "Parameters without a value (parameters.csv, milliseconds)"]
        lines += [f"  {n}" for n in open_params]
    if result.failed:
        lines += ["", "Files that could not be converted"]
        lines += [f"  {n}: {why}" for n, why in result.failed]
    lines += ["", "-" * 70, ""]
    lines.append("\n\n".join(r.render() for r in reports))
    result.text = "\n".join(lines) + "\n"
    write_text(out_dir / "conversion_report.txt", result.text)
    write_text(project.xcp_report, xcp_report_text(project, label_rows, params))
    log(head)
    log(f"output: {out_dir}")
    return result
