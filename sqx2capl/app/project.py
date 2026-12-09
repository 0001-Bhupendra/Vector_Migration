"""
project.py - one ECU project = one folder in sqx2capl/projects/<NAME>/

    project.json      name, CANoe database names, binding mode (SIM / REAL), optional build sources
    label_map.csv     every dSPACE label of the project and what it is in CANoe (BUS / HIL / XCP / SYSVAR / NONE)
    bindings.csv      the CANoe system variable of every non-bus label: sim_target now, real_target later
    dtc_table.csv     DTC name -> 3 byte code (copied from the dSPACE DTC_config)
    parameters.csv    ECU parameters that cannot be read (value in ms), e.g. for Wait_Param
    xcp_report.txt    which ECU variables (XCP) are available / missing      (written by the tool)

All of these are plain text; project.json is the only file with structure. New project: copy a folder,
change project.json and run tools/build_signal_map.py (see README.txt).
"""

import json
from pathlib import Path

from bindings import MODE_NAMES

DEFAULT_MODES = {"HIL": "SIM", "CTL": "SIM", "XCP": "SIM"}


class Project:
    def __init__(self, folder):
        self.folder = Path(folder)
        self.json_path = self.folder / "project.json"
        with open(self.json_path, encoding="utf-8") as f:
            self.data = json.load(f)
        self.name = self.data["name"]

    # ---- files -------------------------------------------------------------------
    @property
    def label_map(self):
        return self.folder / "label_map.csv"

    @property
    def bindings(self):
        return self.folder / "bindings.csv"

    @property
    def dtc_table(self):
        return self.folder / "dtc_table.csv"

    @property
    def parameters(self):
        return self.folder / "parameters.csv"

    @property
    def xcp_report(self):
        return self.folder / "xcp_report.txt"

    # ---- settings ----------------------------------------------------------------
    @property
    def title(self):
        return self.data.get("title", self.name)

    @property
    def modes(self):
        modes = dict(DEFAULT_MODES)
        modes.update(self.data.get("binding_mode", {}))
        return modes

    def set_mode(self, kind, mode):
        """Persist binding_mode[kind] = SIM | REAL into project.json."""
        if kind not in MODE_NAMES or mode not in ("SIM", "REAL"):
            raise ValueError(f"binding mode {kind}={mode} is not valid")
        self.data.setdefault("binding_mode", dict(DEFAULT_MODES))[kind] = mode
        with open(self.json_path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(self.data, f, indent=2, ensure_ascii=False)
            f.write("\n")

    def source(self, key):
        """Absolute path of a build source (signal_mapping, db_dir, workbook, dtc_config), or None."""
        value = self.data.get("sources", {}).get(key)
        return (self.folder / value).resolve() if value else None


def find_projects(projects_dir):
    """All project folders (those with a project.json), sorted by name."""
    return [Project(p.parent) for p in sorted(Path(projects_dir).glob("*/project.json"))]
