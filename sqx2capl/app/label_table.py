"""
label_table.py - which dSPACE labels exist on this project?

The sequences use dSPACE variable names ("labels") such as si_sys_TcSen_bTermS (stimulus)
or so_sys_F040_KeySts_BHCAN (observed value). Not every label exists on every ECU project.

`projects/<NAME>/label_map.csv` (written by tools/build_signal_map.py) lists every label with a
`kind`:
    HIL / BUS / XCP / SYSVAR   -> there is a source in CANoe, the call is generated normally
    NONE                       -> no source on this project

The converter uses this table only to decide "generate the line" or "comment the line out".
A label that is not in the table at all is treated like NONE (and reported), so nothing is
ever silently dropped or silently passed. Every label that was asked for and is not available is
remembered in `missing` (label -> reason) for the final report.
"""

import csv


class LabelTable:
    def __init__(self, csv_path, project):
        self.project = project
        self._rows = {}
        self.missing = {}
        with open(csv_path, newline="", encoding="utf-8-sig") as f:
            for row in csv.DictReader(f, delimiter=";"):
                self._rows[row["label"]] = row

    @property
    def rows(self):
        return list(self._rows.values())

    def available(self, label):
        row = self._rows.get(label)
        ok = row is not None and row["kind"] != "NONE"
        if not ok:
            self.missing[label] = self.reason(label)
        return ok

    def reason(self, label):
        """Text for the '// F244: not found - ...' comment."""
        row = self._rows.get(label)
        if row is None:
            return f"{self.project}: not found - '{label}' is not in label_map.csv"
        note = row.get("note", "")
        note = note.replace(f"{self.project}: ", "", 1)
        return f"{self.project}: not found - {note}"
