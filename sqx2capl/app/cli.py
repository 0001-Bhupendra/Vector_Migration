"""
cli.py - command line of sqx2capl.

    python cli.py                                     asks the questions (project, .sqx folder, output)
    python cli.py --project F244 --sqx-dir <folder>   all .sqx of a folder
    python cli.py --project F244 --sqx a.sqx b.sqx    single files
    python cli.py --project F244 --set-mode HIL=REAL  switch the I/O of the project to the real VT card
    python cli.py --list-projects | --list-blocks

--set-mode KIND=SIM|REAL   KIND is HIL (VT channels), CTL (rest-bus control) or XCP (ECU variables).
                           It is saved in project.json; the conversion that follows uses it.
"""

import argparse
import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(APP_DIR))

from bindings import MODE_NAMES                       # noqa: E402
from block_catalog import CATALOG                     # noqa: E402
from packager import DEFAULT_OUT, TOOL_ROOT, build_package   # noqa: E402
from project import find_projects                     # noqa: E402

PROJECTS_DIR = TOOL_ROOT / "projects"


def list_blocks():
    print("dSPACE block type -> CAPL (see app/block_catalog.py)\n")
    for handler in dict.fromkeys(CATALOG.values()):
        print(f"  {handler.__doc__.strip()}")


def _ask(text, default=""):
    answer = input(f"{text}" + (f" [{default}]" if default else "") + ": ").strip().strip('"')
    return answer or default


def _choose_project(projects, name):
    by_name = {p.name: p for p in projects}
    if name:
        if name not in by_name:
            raise SystemExit(f"unknown project '{name}'. Available: {', '.join(by_name) or '(none)'}")
        return by_name[name]
    if not projects:
        raise SystemExit(f"no project found in {PROJECTS_DIR}")
    if len(projects) == 1:
        return projects[0]
    print("Projects:")
    for p in projects:
        print(f"  {p.name:10s} {p.title}")
    return by_name[_ask("Project", projects[0].name)]


def _parse_modes(items, project):
    for item in items:
        kind, _, mode = item.partition("=")
        kind, mode = kind.upper(), mode.upper()
        if kind not in MODE_NAMES or mode not in ("SIM", "REAL"):
            raise SystemExit(f"--set-mode {item}: use KIND=SIM|REAL with KIND one of {', '.join(MODE_NAMES)}")
        project.set_mode(kind, mode)
        print(f"{project.name}: {kind} -> {mode}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--project", help="project name (folder in projects/)")
    ap.add_argument("--sqx", type=Path, nargs="+", help="one or more .sqx files")
    ap.add_argument("--sqx-dir", type=Path, help="folder with .sqx files")
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT, help=f"output folder (default {DEFAULT_OUT})")
    ap.add_argument("--set-mode", nargs="+", default=[], metavar="KIND=SIM|REAL")
    ap.add_argument("--list-projects", action="store_true")
    ap.add_argument("--list-blocks", action="store_true")
    args = ap.parse_args(argv)

    projects = find_projects(PROJECTS_DIR)
    if args.list_blocks:
        list_blocks()
        return 0
    if args.list_projects:
        for p in projects:
            print(f"{p.name:10s} {p.title}")
        return 0

    interactive = not (args.sqx or args.sqx_dir or args.set_mode)
    project = _choose_project(projects, args.project)
    _parse_modes(args.set_mode, project)

    files = list(args.sqx or [])
    if args.sqx_dir:
        files += sorted(args.sqx_dir.glob("*.sqx"))
    if interactive:
        folder = Path(_ask("Folder with the .sqx files", str(Path.cwd())))
        files = sorted(folder.glob("*.sqx"))
        args.out = Path(_ask("Output folder", str(args.out)))
    if not files:
        if args.set_mode:
            print("modes saved; give --sqx or --sqx-dir to convert")
            return 0
        print("no .sqx files found")
        return 1

    result = build_package(project, files, args.out)
    return 1 if result.failed else 0


if __name__ == "__main__":
    sys.exit(main())
