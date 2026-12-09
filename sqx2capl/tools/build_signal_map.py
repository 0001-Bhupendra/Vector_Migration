"""
build_signal_map.py - prepare a project folder from the dSPACE files (run once per project, or when
the .sqx files, DBC / LDF / A2L or the dSPACE DTC table change).

    python build_signal_map.py --project F244 --sqx-dir <folder with the .sqx files>

Reads (paths in projects/<NAME>/project.json, "sources", relative to the project folder):
    signal_mapping   dSPACE Signal_Mapping.py       label -> bus / IO path
    db_dir           folder searched recursively for DBC / LDF / A2L
    workbook         pin master (.xlsx), sheet dSPACE_Link: label -> VT channel name   (optional)
    dtc_config       dSPACE F175_DTC_Config.py      DTC name -> code                    (optional)
and the "profile" in project.json (rules that belong to this ECU project, see projects/F244/project.json).

Writes into the project folder:
    label_map.csv    one row per label: kind, target, status               (REVIEW THIS FILE)
    bindings.csv     merged: new labels are added, your real_target entries are kept
    dtc_table.csv    DTC name -> 3 byte code, copied from the dSPACE table
    xcp_report.txt   which ECU variables / sources are available or missing

Kinds: HIL (VT channel), BUS (DBC / LDF signal), XCP (ECU variable), SYSVAR (rest-bus control), NONE.
Standard library only.
"""
import argparse
import ast
import csv
import os
import re
import sys
import xml.etree.ElementTree as ET
from collections import OrderedDict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "app"))

import bindings                                     # noqa: E402
import dtc_table                                    # noqa: E402
from build_pin_master import Workbook               # noqa: E402
from packager import xcp_report_text                # noqa: E402
from parameters import Parameters                   # noqa: E402
from project import Project                         # noqa: E402
from resolve_signals import Resolver, parse_label   # noqa: E402

PROJECTS_DIR = HERE.parent / "projects"
HELPER_LABEL_RE = re.compile(r"(_Enable$|_crc$|_MsgCounter_tmpsteplen$)")
LABEL_FIELDS = ["label", "uses", "kind", "target", "writable", "status", "note"]


# ---------------------------------------------------------------- inputs
def _uv(s):
    if s is None:
        return ""
    s = s.strip()
    m = re.fullmatch(r"u?'(.*)'", s, re.S)
    return m.group(1) if m else s


def collect_labels(sqx_files):
    """labels used by ENABLED blocks -> {label: number of uses}"""
    used = OrderedDict()
    for f in sqx_files:
        for b in ET.parse(f).getroot().iter("Block"):
            if b.get("EnableMode") == "False":
                continue
            d = {}
            for tag in ("InheritedDataObjects", "DataObjects"):
                for dos in b.findall(tag):
                    for x in dos.findall("DOB"):
                        d[_uv(x.get("Name"))] = _uv(x.get("Value"))
            names = [d[k] for k in ("VariableName", "Signal", "Signal_1", "Signal_2") if d.get(k)]
            names += re.findall(r"u'([^']+)'", d.get("VariablesToCapture", ""))
            for n in names:
                used[n] = used.get(n, 0) + 1
    return used


def load_hil_links(workbook):
    """label -> VT channel name (sheet dSPACE_Link)"""
    out = {}
    if not workbook:
        return out
    for r in Workbook(workbook).rows("dSPACE_Link")[1:]:
        vt, labels = r.get("C", ""), r.get("I", "")
        if not vt or not labels:
            continue
        for lab in re.split(r"[;,\s]+", labels):
            if lab:
                out[lab] = vt
    return out


def load_signal_mapping(path):
    """Signal_Mapping.py -> dict. The file is parsed, not executed."""
    with open(path, encoding="latin-1") as f:
        tree = ast.parse(f.read())
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "Signal_Mapping" for t in node.targets):
            return ast.literal_eval(node.value)
    raise ValueError(f"no Signal_Mapping dictionary in {path}")


# ---------------------------------------------------------------- resolution
def db_name(net, profile):
    return profile["db_names"].get(net.label) or re.sub(r"\W", "_", os.path.splitext(net.file)[0])


def resolve_all(labels, profile, hil, sm, resolver, a2l):
    rset = profile["resolve_set"]
    rows = []
    for label, uses in labels.items():
        row = dict(label=label, uses=uses, kind="NONE", target="", writable=0, status="", note="")

        def bus(token, msg, sig, direction, prefix=""):
            res = resolver.resolve(rset, token, msg, sig)
            if res["status"].startswith("OK"):
                net = resolver.sets[rset][token]
                row.update(kind="BUS", target=f"${db_name(net, profile)}::{res['msg']}::{res['sig']}",
                           writable=1 if direction == "TX" else 0,
                           status=prefix + res["status"], note=f"{res['net']} {res['id']}")
            else:
                row.update(status=f"{rset}: not found ({res['status']})", note=f"{token}/{msg}/{sig}")

        aliases = profile.get("aliases", {})
        if label in profile.get("unavailable", {}):
            row.update(status="not available", note=profile["unavailable"][label])
        elif label in hil:
            row.update(kind="HIL", target=hil[label], writable=1, status="OK", note="VT channel (dSPACE_Link)")
        elif label in aliases:
            token, msg, sig, direction = aliases[label]
            bus(token, msg, sig, direction, "alias, ")
        elif label in sm and parse_label(sm[label]) and not HELPER_LABEL_RE.search(label):
            _kind, token, msg, direction, sig = parse_label(sm[label])
            bus(token, msg, sig, direction)
        elif HELPER_LABEL_RE.search(label):
            row.update(kind="SYSVAR", target=label, writable=1, status="OK", note="rest-bus control")
        elif label in profile.get("xcp", {}):
            cand = profile["xcp"][label]
            if a2l and cand in a2l:
                row.update(kind="XCP", target=cand, writable=0, status="CANDIDATE - confirm",
                           note="A2L name guessed from the label")
            else:
                row.update(status="A2L candidate not found", note=cand)
        else:
            row.update(status="not in any source", note="no Signal_Mapping, VT or XCP entry")
        rows.append(row)

    for p in profile.get("proxy", []):
        rows.append(dict(label=p, uses=0, kind="SYSVAR", target=p, writable=1, status="OK",
                         note="dSPACE proxy parameter"))
    return rows


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--project", required=True)
    ap.add_argument("--sqx-dir", required=True, type=Path, help="folder with the .sqx files of the project")
    a = ap.parse_args()

    project = Project(PROJECTS_DIR / a.project)
    profile = project.data["profile"]
    src = {k: project.source(k) for k in ("signal_mapping", "db_dir", "workbook", "dtc_config")}
    for key in ("signal_mapping", "db_dir"):
        if not src[key] or not src[key].exists():
            raise SystemExit(f"project.json: sources.{key} is missing or does not exist ({src[key]})")

    sqx_files = sorted(a.sqx_dir.glob("*.sqx"))
    if not sqx_files:
        raise SystemExit(f"no .sqx files in {a.sqx_dir}")
    labels = collect_labels(sqx_files)
    for lib_label in profile.get("library_labels", []):
        labels.setdefault(lib_label, 0)

    resolver = Resolver(str(src["db_dir"]), profile.get("lin_tokens"))
    rows = resolve_all(labels, profile, load_hil_links(src["workbook"]), load_signal_mapping(src["signal_mapping"]),
                       resolver, set(resolver.a2l or []))
    rows.sort(key=lambda r: r["label"])

    with open(project.label_map, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=LABEL_FIELDS, delimiter=";")
        w.writeheader()
        w.writerows(rows)
    label_rows = [{k: str(v) for k, v in r.items()} for r in rows]
    bind_rows = bindings.merge(label_rows, bindings.load(project.bindings))
    bindings.save(project.bindings, bind_rows)

    kinds = {}
    for r in rows:
        kinds[r["kind"]] = kinds.get(r["kind"], 0) + 1
    print(f"{project.name}: {len(rows)} labels from {len(sqx_files)} file(s): {kinds}")

    if src["dtc_config"] and src["dtc_config"].exists():
        dtc_rows = dtc_table.read_dspace_config(src["dtc_config"])
        dtc_table.save(project.dtc_table, dtc_rows)
        differ = dtc_table.check_sae(dtc_rows)
        print(f"dtc_table.csv: {len(dtc_rows)} DTCs, SAE derivation differs for {len(differ)}")
        for r in differ[:10]:
            print(f"   {r['dtc']}: dSPACE {r['code']}, SAE gives {dtc_table.sae_to_code(r['dtc'])}")
    else:
        print("dtc_table.csv: no dtc_config source, DTC names are passed on as SAE names")

    xcp_text = xcp_report_text(project, label_rows, Parameters(project.parameters))
    project.xcp_report.write_text(xcp_text, encoding="utf-8", newline="\r\n")
    print(xcp_text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
