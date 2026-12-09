"""
bindings.py - WHERE does each non-bus signal live in CANoe?  (simulated now, real later)

Every label of kind HIL / SYSVAR / XCP is a CANoe system variable "Namespace::Name".
bindings.csv holds two targets for each of them:

    sim_target    used while the real hardware is not there (plain system variables that you can
                  set and watch in a panel; the file Sysvars_<project>.vsysvar creates them)
    real_target   filled in by YOU when the real thing exists (VT System channel, rest-bus control
                  variable of your RBS, XCP/A2L variable of the ECU). Empty = not bound yet.

Which of the two is used is decided per kind by `binding_mode` in project.json (SIM or REAL), or
by the "Bindings" tab of the GUI. Switching a kind from SIM to REAL and running the tool again is
all that is needed once the VT card is available; no test has to be touched.

A label in REAL mode with an empty real_target is NOT available: tests that use it fail with a clear
message instead of silently talking to the wrong thing.

bindings.csv is never overwritten blindly: merge() keeps every real_target you entered.
"""

import csv
import re

FIELDS = ["label", "kind", "sim_target", "real_target", "hint"]

# kind in label_map.csv -> (mode name in project.json, index of the CAPL mode flag, sim namespace)
KINDS = {
    "HIL":    ("HIL", 0, "HIL"),
    "SYSVAR": ("CTL", 1, "Ctl"),
    "XCP":    ("XCP", 2, "XCP"),
}
MODE_NAMES = ("HIL", "CTL", "XCP")

TARGET_RE = re.compile(r"^[A-Za-z_]\w*(::[A-Za-z_]\w*)+$")


def split_target(text):
    """'VT::C42_Hazard' -> ('VT', 'C42_Hazard');  'A::B::x' -> ('A::B', 'x');  '' -> None"""
    text = (text or "").strip()
    if not text:
        return None
    ns, _, name = text.rpartition("::")
    return ns, name


def check_target(text):
    """None if the text is a valid 'Namespace::Name' (or empty), else a message."""
    text = (text or "").strip()
    if text and not TARGET_RE.match(text):
        return f"'{text}' is not of the form Namespace::Variable (letters, digits, underscore)"
    return None


def default_row(label_row):
    kind = label_row["kind"]
    ns = KINDS[kind][2]
    return {"label": label_row["label"], "kind": kind,
            "sim_target": f"{ns}::{label_row['target']}", "real_target": "",
            "hint": label_row.get("note", "")}


def load(path):
    """-> {label: row}. A missing file is an empty table."""
    try:
        with open(path, newline="", encoding="utf-8-sig") as f:
            return {r["label"]: r for r in csv.DictReader(f, delimiter=";")}
    except FileNotFoundError:
        return {}


def merge(label_rows, existing):
    """Rows for every bindable label; real_target (and a hand edited sim_target) are kept."""
    out = []
    for lr in label_rows:
        if lr["kind"] not in KINDS:
            continue
        row = default_row(lr)
        old = existing.get(lr["label"])
        if old:
            row["real_target"] = (old.get("real_target") or "").strip()
            if (old.get("sim_target") or "").strip():
                row["sim_target"] = old["sim_target"].strip()
        out.append(row)
    return out


def save(path, rows):
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, delimiter=";")
        w.writeheader()
        w.writerows(rows)


def summary(rows, modes):
    """{kind mode name: (total, real bound, mode)} for the report / GUI."""
    out = {}
    for name in MODE_NAMES:
        kinds = [k for k, v in KINDS.items() if v[0] == name]
        mine = [r for r in rows if r["kind"] in kinds]
        out[name] = (len(mine), sum(1 for r in mine if (r.get("real_target") or "").strip()), modes.get(name, "SIM"))
    return out
