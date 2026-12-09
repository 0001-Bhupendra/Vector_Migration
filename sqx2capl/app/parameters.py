"""
parameters.py - values of ECU parameters that the sequences use but CANoe cannot read.

Example: block Wait_Param waits for the time held in the ECU parameter
`p_F040_T_MaturationFault_BRAKE_FE3`. dSPACE reads it from the ECU; if the A2L has no such variable
(see xcp_report.txt) nobody can read it here. Enter the value once in parameters.csv (milliseconds):

    parameter;value_ms;note
    p_F040_T_MaturationFault_BRAKE_FE3;1500;from the function specification

The converter then writes a fixed wait (Tc_WaitMs). Without a value it writes Tc_WaitParam, which
FAILS at run time ("no source") so that a missing value can never pass unnoticed.
Time unit of every Wait_Param parameter: milliseconds (decision of the project).
"""

import csv

FIELDS = ["parameter", "value_ms", "note"]


class Parameters:
    def __init__(self, path=None):
        self.values = {}
        self.names = []
        if path:
            try:
                with open(path, newline="", encoding="utf-8-sig") as f:
                    for r in csv.DictReader(f, delimiter=";"):
                        self.names.append(r["parameter"])
                        text = (r.get("value_ms") or "").strip()
                        if text:
                            self.values[r["parameter"]] = float(text)
            except FileNotFoundError:
                pass

    def value_ms(self, name):
        """milliseconds, or None if the value was not entered"""
        return self.values.get(name)


def add_missing(path, names):
    """Append parameter names that are not in parameters.csv yet (empty value). Returns the new ones."""
    known = set()
    rows = []
    try:
        with open(path, newline="", encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f, delimiter=";"))
            known = {r["parameter"] for r in rows}
    except FileNotFoundError:
        pass
    new = [n for n in names if n not in known]
    if new or not rows:
        rows += [{"parameter": n, "value_ms": "", "note": "enter the value in ms"} for n in new]
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS, delimiter=";")
            w.writeheader()
            w.writerows(rows)
    return new
