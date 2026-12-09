"""
sysvars.py - write the CANoe system variable file (.vsysvar) for the SIM targets of a project.

In SIM mode the HIL channels, the rest-bus control variables and the XCP variables are plain system
variables. Importing this file into the CANoe configuration creates them, so the generated tests can
run (and be exercised from a panel) before any hardware is bound.
In REAL mode they are not needed: the real targets are VT channels / RBS variables / XCP devices.

Only the sim_target of bindings.csv is used. Names are "Namespace::Variable" with ONE namespace level.
Control variables start at 1 (normal), proxy parameters and everything else at 0.
All variables are float, matching sysGetVariableFloat / sysSetVariableFloat in the library.

VERIFY ON IMPORT: the attribute set below follows CANoe 20 files. If CANoe rejects the file, create
one variable by hand, export it, and adapt VAR_TEMPLATE.
"""

from xml.sax.saxutils import quoteattr

from bindings import split_target

VAR_TEMPLATE = ('      <variable anlyzLocal="2" readOnly="false" valueSequence="false" unit="" name={name} '
                'comment={comment} bitcount="64" isSigned="true" encoding="65001" type="double" '
                'startValue="{start}" minValue="-1000000" minValuePhys="-1000000" '
                'maxValue="1000000" maxValuePhys="1000000" />')

NAMESPACE_COMMENT = {
    "HIL": "VT System channels (HIL I/O), simulated",
    "Ctl": "Rest-bus control and proxy parameters (1 = normal, 0 = fault)",
    "XCP": "ECU variables (XCP), simulated",
}


def render(bindings, start_zero=()):
    """bindings: rows of bindings.csv. start_zero: labels whose start value is 0 instead of 1 (Ctl only)."""
    spaces = {}
    for row in bindings:
        target = split_target(row["sim_target"])
        if not target or "::" in target[0]:
            continue            # nested namespaces are not generated, create them by hand
        ns, name = target
        start = 1 if (ns == "Ctl" and row["label"] not in start_zero) else 0
        spaces.setdefault(ns, {})[name] = (row.get("hint", ""), start)

    xml = ['<?xml version="1.0" encoding="utf-8"?>', '<systemvariables version="4">',
           '  <namespace name="" comment="">']
    for ns in sorted(spaces):
        xml.append(f"    <namespace name={quoteattr(ns)} comment={quoteattr(NAMESPACE_COMMENT.get(ns, ''))}>")
        for name in sorted(spaces[ns]):
            comment, start = spaces[ns][name]
            xml.append(VAR_TEMPLATE.format(name=quoteattr(name), comment=quoteattr(comment), start=start))
        xml.append("    </namespace>")
    xml += ["  </namespace>", "</systemvariables>"]
    count = sum(len(v) for v in spaces.values())
    return "\n".join(xml) + "\n", count
