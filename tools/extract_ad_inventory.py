"""Extract an inventory of an AutomationDesk library (.tbx files) as Markdown.

For every .tbx file a Markdown tree is written (block type, name, enabled flag,
dSPACE library link, parameters, embedded Python code, IF conditions) plus an
index file with per-block statistics. The output is the input for the
AutomationDesk -> CANoe CAPL migration analysis.

Usage:
    python extract_ad_inventory.py <library_dir> <output_dir>
"""

import os
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter

COMMON_ATTRS = {
    "Name", "Author", "Description", "LibraryDescription", "ResultLevel",
    "CreationDate", "ModifyTime", "_CustomAttributes", "DevelopmentNode",
    "Guid", "EnableMode", "CollapsedState", "ConstructorType", "InDOB",
    "OutDOB", "CommandForEdit", "ProtoType", "ReferenceName", "ValuesOnly",
    "Values", "IsDynamicLink", "CustomLibraryLink", "Command", "_HideElseTree",
    "{http://www.w3.org/2001/XMLSchema-instance}type",
}
MAX_VALUE_LEN = 300


def unrepr(text):
    """Decode a Python 2 repr string such as u'abc\\n' into plain text."""
    if text is None:
        return ""
    s = text.strip()
    if s[:1] in ("u", "U") and s[1:2] in ("'", '"'):
        s = s[1:]
    if len(s) >= 2 and s[0] == s[-1] and s[0] in ("'", '"'):
        inner = s[1:-1]
        try:
            return inner.encode("latin-1", "backslashreplace").decode("unicode_escape")
        except (UnicodeDecodeError, UnicodeEncodeError):
            return inner
    return s


def short(text, limit=MAX_VALUE_LEN):
    text = text.replace("\r", " ").replace("\n", " ")
    return text if len(text) <= limit else text[:limit] + "..."


class Node:
    """One block of the AutomationDesk tree."""

    def __init__(self, elem, depth):
        self.depth = depth
        self.type = elem.get("{http://www.w3.org/2001/XMLSchema-instance}type", elem.tag)
        self.name = unrepr(elem.get("Name"))
        self.enabled = elem.get("EnableMode", "True") != "False"
        self.link = unrepr(elem.get("CustomLibraryLink"))
        self.command = unrepr(elem.get("Command")) if elem.get("Command") else ""
        self.conditions = []
        self.params = []
        self.extra = []
        self.paths = []
        for key, val in elem.attrib.items():
            if key not in COMMON_ATTRS:
                self.extra.append("%s=%s" % (key, short(unrepr(val), 120)))
        self._read_params(elem)

    def _read_params(self, elem):
        for container in elem:
            if container.tag not in ("DataObjects", "InheritedDataObjects"):
                continue
            for dob in container.findall("DOB"):
                value = dob.get("Value")
                text = unrepr(value) if value is not None else ""
                if not text:
                    for sub in dob.iter("Value"):
                        if sub.get("PathName"):
                            text = unrepr(sub.get("PathName"))
                            break
                if text:
                    self.params.append((unrepr(dob.get("Name")),
                                        dob.get("InDOB", ""), dob.get("OutDOB", ""),
                                        short(text)))


def walk(elem, depth, parent, out):
    for child in elem:
        if child.tag == "Block":
            node = Node(child, depth)
            out.append(node)
            walk(child, depth + 1, node, out)
        else:
            if parent is not None:
                if child.tag == "File":
                    for val in child.iter("Value"):
                        if val.get("PathName"):
                            parent.paths.append(unrepr(val.get("PathName")))
                for val in child.iter("Value"):
                    if val.get("ConditionTerm"):
                        parent.conditions.append(unrepr(val.get("ConditionTerm")))
            walk(child, depth, parent, out)


def parse_tbx(path):
    tree = ET.parse(path)
    root = tree.getroot()
    nodes = []
    walk(root, 0, None, nodes)
    return nodes


def render(nodes):
    lines = []
    for node in nodes:
        pad = "  " * node.depth
        flag = "" if node.enabled else " **[DISABLED]**"
        link = " -> `%s`" % node.link if node.link else ""
        lines.append("%s- `%s` **%s**%s%s" % (pad, node.type, node.name, link, flag))
        for cond in node.conditions:
            lines.append("%s  - condition: `%s`" % (pad, short(cond)))
        for path in node.paths:
            lines.append("%s  - file: `%s`" % (pad, short(path)))
        for extra in node.extra:
            lines.append("%s  - attr: %s" % (pad, extra))
        for name, in_dob, out_dob, text in node.params:
            lines.append("%s  - param `%s` (in=%s out=%s) = `%s`" % (pad, name, in_dob, out_dob, text))
        if node.command:
            lines.append("%s  - python:" % pad)
            lines.append("%s    ```python" % pad)
            for code_line in node.command.splitlines():
                lines.append("%s    %s" % (pad, code_line))
            lines.append("%s    ```" % pad)
    return "\n".join(lines) + "\n"


def stats(nodes):
    types = Counter(n.type for n in nodes)
    links = Counter(n.link for n in nodes if n.link)
    code_lines = sum(len(n.command.splitlines()) for n in nodes if n.command)
    code = "\n".join(n.command for n in nodes if n.command)
    imports = sorted(set(re.findall(r"^\s*(?:import|from)\s+([\w\.]+)", code, re.M)))
    return types, links, code_lines, imports


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        return 1
    lib_dir = os.path.abspath(sys.argv[1])
    out_dir = os.path.abspath(sys.argv[2])
    if not os.path.isdir(lib_dir):
        print("Library directory not found: %s" % lib_dir)
        return 1
    os.makedirs(out_dir, exist_ok=True)

    index = ["# AutomationDesk block inventory", ""]
    index.append("| Block file | Block name | Nodes | Exec code lines | dSPACE/ext links | Python imports |")
    index.append("|---|---|---|---|---|---|")
    total_links = Counter()
    for root, _dirs, files in os.walk(lib_dir):
        for fname in sorted(files):
            if not fname.lower().endswith(".tbx"):
                continue
            path = os.path.join(root, fname)
            try:
                nodes = parse_tbx(path)
            except (ET.ParseError, OSError) as exc:
                print("FAILED %s: %s" % (fname, exc))
                continue
            if not nodes:
                continue
            top = nodes[0]
            safe = re.sub(r"[^\w\-]+", "_", top.name) or fname
            out_name = "%s__%s.md" % (safe, fname[:8])
            with open(os.path.join(out_dir, out_name), "w", encoding="utf-8") as handle:
                handle.write("# %s\n\nSource: `%s`\n\n" % (top.name, fname))
                handle.write(render(nodes))
            _types, links, code_lines, imports = stats(nodes)
            total_links.update(links)
            link_txt = ", ".join("%s x%d" % (k, v) for k, v in links.most_common(6))
            index.append("| %s | %s | %d | %d | %s | %s |" % (
                out_name, top.name, len(nodes), code_lines, link_txt, ", ".join(imports)))
    index.append("")
    index.append("## Link totals")
    for name, count in total_links.most_common():
        index.append("- %s: %d" % (name, count))
    with open(os.path.join(out_dir, "_INDEX.md"), "w", encoding="utf-8") as handle:
        handle.write("\n".join(index) + "\n")
    print("Done. Output in %s" % out_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
