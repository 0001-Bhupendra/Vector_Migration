"""
dtc_table.py - DTC codes as the dSPACE project defines them.

dSPACE keeps one entry per DTC in F175_DTC_Config.py:

    "B106423": {"ID_Active": {"0x906423": "0x2F"}},        SAE name -> 3 byte code : status byte

The test sequences use the SAE name ("U1A2292"). The converter writes the 3 byte code ("0xDA2292")
into the CAPL call, so the CAPL library sends exactly the code dSPACE sends. Without an entry
the SAE name is passed on and the library derives the code from it (SAE J2012).

dtc_table.csv (project folder) is the readable copy of the dSPACE table:   dtc;code;active_status

check_sae() compares the SAE derivation with the dSPACE code for every entry; the tool prints
the entries that differ (none for the F175 table).
"""

import ast
import csv
import re

FIELDS = ["dtc", "code", "active_status"]
_SAE_RE = re.compile(r"^([PCBU])([0-3])([0-9A-F])([0-9A-F]{4})$", re.I)
_TYPE_BITS = {"P": 0, "C": 1, "B": 2, "U": 3}


def read_dspace_config(path):
    """F175_DTC_Config.py -> [{dtc, code, active_status}]. The file is parsed, never executed."""
    with open(path, encoding="latin-1") as f:
        tree = ast.parse(f.read())
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "DTC_config" for t in node.targets):
            config = ast.literal_eval(node.value)
            break
    else:
        raise ValueError("no DTC_config dictionary found in " + str(path))

    rows = []
    for dtc, entry in config.items():
        for code, status in entry.get("ID_Active", {}).items():
            rows.append({"dtc": dtc.upper(), "code": "0x" + code[2:].upper(), "active_status": status})
    return rows


def sae_to_code(dtc):
    """'U1A2292' -> '0xDA2292' (SAE J2012 two bit type + digit), or None if the text is not an SAE name."""
    m = _SAE_RE.match(dtc.strip())
    if not m:
        return None
    t, d1, d2, rest = m.groups()
    first = (_TYPE_BITS[t.upper()] << 6) | (int(d1) << 4) | int(d2, 16)
    return f"0x{first:02X}{rest.upper()}"


def check_sae(rows):
    """Entries where the SAE derivation differs from the dSPACE code."""
    return [r for r in rows if sae_to_code(r["dtc"]) != r["code"]]


def save(path, rows):
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, delimiter=";")
        w.writeheader()
        w.writerows(sorted(rows, key=lambda r: r["dtc"]))


class DtcTable:
    """Lookup used by the converter. A missing file is an empty table."""

    def __init__(self, path=None):
        self.codes = {}
        if path:
            try:
                with open(path, newline="", encoding="utf-8-sig") as f:
                    for r in csv.DictReader(f, delimiter=";"):
                        self.codes[r["dtc"].upper()] = r["code"]
            except FileNotFoundError:
                pass

    def lookup(self, dtc):
        """-> (text for the CAPL call, comment or ''). Hex code if known, else the SAE name."""
        key = dtc.strip().upper()
        if key in self.codes:
            return self.codes[key], key
        if key.startswith("0X"):
            return "0x" + key[2:], ""
        return dtc.strip(), "not in dtc_table.csv: SAE name passed on"
