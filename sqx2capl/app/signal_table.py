"""
signal_table.py - write Gen_Signals.cin, the CAPL signal table of one project.

Input : the rows of label_map.csv (label -> kind / target) and bindings.csv (sim / real target)
Output: CAPL text that gives the library (Sig_Core.cin) these functions:

    Gen_SigIdByLabel / Gen_SigAvailable / Gen_SigWritable / Gen_SigRead / Gen_SigWrite

Kinds (column `kind` of label_map.csv)
    BUS     CAN/LIN signal of a DBC / LDF:  $<database>::<message>::<signal>
    HIL     I/O channel:      system variable  <bound namespace>::<variable>   (VT System card)
    SYSVAR  rest-bus control: system variable  <bound namespace>::<variable>   (Ctl::<label> by default)
    XCP     ECU variable:     system variable  <bound namespace>::<variable>   (XCP::<A2L name> by default)
    NONE    no source on this project; the reason is in label_map.csv

For HIL / SYSVAR / XCP the target comes from bindings.csv. A per-kind flag in the generated file
(gBindReal) selects the `sim_target` or the `real_target` column; see bindings.py.
"""

from bindings import KINDS, MODE_NAMES, split_target


def _q(text):
    return text.replace("\\", "\\\\").replace('"', '\\"')


def _targets(row, binding):
    """(sim ns, sim name, real ns, real name); an empty real target gives empty strings."""
    sim = split_target(binding["sim_target"]) if binding else None
    real = split_target(binding["real_target"]) if binding else None
    return (sim or ("", "")) + (real or ("", ""))


def emit(rows, bindings, project, modes, sources):
    """rows: label_map rows (dict, strings); bindings: {label: row}; modes: {"HIL": "SIM", ...}."""
    rows = [r for r in rows]
    L = []
    a = L.append
    a("/*@!Encoding:1252*/")
    a("/*")
    a(f" * Gen_Signals.cin - GENERATED signal table of project {project}. Do not edit: run the tool again.")
    a(" * ----------------------------------------------------------------------------")
    for s in sources:
        a(f" * source: {s}")
    a(" *")
    a(" * BUS    -> CAPL symbol $<database>::<message>::<signal> (database names as in the CANoe configuration)")
    a(" * HIL / SYSVAR / XCP -> system variable, chosen by the binding mode below:")
    a(" *          SIM  = sim_target  column of bindings.csv (plain system variables, no hardware needed)")
    a(" *          REAL = real_target column (VT channel / rest-bus control variable / XCP variable)")
    a(" * NONE   -> no source on this project (reason on the entry)")
    a(" *")
    a(" * VERIFY ON FIRST COMPILE: the $database::message::signal symbol syntax and the database names.")
    a(" * NOT COMPILED.")
    a(" */")
    a("")
    a("includes")
    a("{")
    a("}")
    a("")
    a("variables")
    a("{")
    a(f"  const int GEN_SIG_COUNT = {len(rows)};")
    a("")
    a("  // Binding kinds (index of gBindReal)")
    a("  const int BIND_HIL = 0;      // VT System I/O channels")
    a("  const int BIND_CTL = 1;      // rest-bus control variables (Enable / CRC / counter / proxy parameters)")
    a("  const int BIND_XCP = 2;      // ECU variables through XCP")
    a("")
    a("  // 0 = use the sim_target column, 1 = use the real_target column. Default = project.json")
    flags = ", ".join("1" if modes.get(n, "SIM") == "REAL" else "0" for n in MODE_NAMES)
    a(f"  int gBindReal[3] = {{ {flags} }};   // HIL, CTL, XCP")
    a("}")
    a("")

    a("void Gen_SetBindMode(int bindKind, int useReal)")
    a("{")
    a("  gBindReal[bindKind] = useReal;")
    a("}")
    a("")
    a("// Fills ns / nm and returns 1, or returns 0 if the target is empty (not bound).")
    a("int Gen_SetTarget(char ns[], char nm[], char n1[], char n2[])")
    a("{")
    a("  if (strlen(n2) == 0) return 0;")
    a('  snprintf(ns, elcount(ns), "%s", n1);')
    a('  snprintf(nm, elcount(nm), "%s", n2);')
    a("  return 1;")
    a("}")
    a("")

    # per-label binding
    a("// System variable of a HIL / SYSVAR / XCP label, selected by gBindReal. 0 = not bound.")
    a("int Gen_SigTarget(int id, char ns[], char nm[])")
    a("{")
    a("  switch (id)")
    a("  {")
    for i, r in enumerate(rows):
        k = r["kind"]
        if k not in KINDS:
            continue
        sn, sv, rn, rv = _targets(r, bindings.get(r["label"]))
        flag = f"gBindReal[BIND_{KINDS[k][0]}]"
        a(f"    case {i}:   // {r['label']}")
        a(f'      if ({flag}) return Gen_SetTarget(ns, nm, "{_q(rn)}", "{_q(rv)}");')
        a(f'      return Gen_SetTarget(ns, nm, "{_q(sn)}", "{_q(sv)}");')
    a("    default: return 0;")
    a("  }")
    a("}")
    a("")

    a("// label -> id (-1 = unknown)")
    a("int Gen_SigIdByLabel(char label[])")
    a("{")
    for i, r in enumerate(rows):
        a(f'  if (strcmp(label, "{_q(r["label"])}") == 0) return {i};')
    a("  return -1;")
    a("}")
    a("")

    a("// 1 if the label has a source on this project (and, for system variables, is bound)")
    a("int Gen_SigAvailable(int id)")
    a("{")
    a("  char ns[64];")
    a("  char nm[64];")
    a("")
    a("  switch (id)")
    a("  {")
    for i, r in enumerate(rows):
        if r["kind"] == "BUS":
            a(f"    case {i}: return 1;   // {r['label']}")
        elif r["kind"] in KINDS:
            a(f"    case {i}: return Gen_SigTarget({i}, ns, nm);   // {r['label']}")
    a("    default: return 0;")
    a("  }")
    a("}")
    a("")

    a("// 1 if the label can be written")
    a("int Gen_SigWritable(int id)")
    a("{")
    a("  switch (id)")
    a("  {")
    for i, r in enumerate(rows):
        if r["kind"] != "NONE" and str(r["writable"]) == "1":
            a(f"    case {i}: return 1;   // {r['label']}")
    a("    default: return 0;")
    a("  }")
    a("}")
    a("")

    a("double Gen_SigRead(int id)")
    a("{")
    a("  char ns[64];")
    a("  char nm[64];")
    a("")
    a("  switch (id)")
    a("  {")
    for i, r in enumerate(rows):
        k = r["kind"]
        if k == "BUS":
            a(f"    case {i}: return {r['target']};   // {r['label']}")
        elif k in KINDS:
            a(f"    case {i}:   // {r['label']}")
            a(f"      if (!Gen_SigTarget({i}, ns, nm)) return 0;")
            a("      return sysGetVariableFloat(ns, nm);")
        else:
            a(f"    // case {i}: {r['label']} - {r['status']}: {r['note']}")
    a("    default: return 0;")
    a("  }")
    a("}")
    a("")

    a("void Gen_SigWrite(int id, double value)")
    a("{")
    a("  char ns[64];")
    a("  char nm[64];")
    a("")
    a("  switch (id)")
    a("  {")
    for i, r in enumerate(rows):
        k = r["kind"]
        if k == "NONE" or str(r["writable"]) != "1":
            continue
        if k == "BUS":
            a(f"    case {i}: {r['target']} = value; break;   // {r['label']}")
        else:
            a(f"    case {i}:   // {r['label']}")
            a(f"      if (Gen_SigTarget({i}, ns, nm)) sysSetVariableFloat(ns, nm, value);")
            a("      break;")
    a("    default: break;")
    a("  }")
    a("}")
    a("")

    # binding report
    a("// Writes the binding state to the Write window (called from the preconditions of every test).")
    a("void Gen_BindingSummary()")
    a("{")
    a("  char ns[64];")
    a("  char nm[64];")
    a("")
    a(f'  write("Signal table {project}: {len(rows)} labels, bindings HIL=%s CTL=%s XCP=%s",')
    a('        gBindReal[BIND_HIL] ? "REAL" : "SIM", gBindReal[BIND_CTL] ? "REAL" : "SIM", gBindReal[BIND_XCP] ? "REAL" : "SIM");')
    for i, r in enumerate(rows):
        if r["kind"] in KINDS:
            a(f'  if (!Gen_SigTarget({i}, ns, nm)) write("  not bound: {_q(r["label"])}");')
    a("}")
    return "\n".join(L) + "\n"
