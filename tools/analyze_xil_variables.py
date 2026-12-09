"""Cross-check the XIL API variable paths used by the AutomationDesk blocks
against the DBC files.

Variable path forms found in the library:
    ()://BusSystems/CAN/<channel>/<message>/<TX|RX>/<signal>   -> bus signal (DBC)
    ()://Model Root/IOUserInterface/...                        -> HIL I/O model (no DBC)

Output (in <output_dir>):
    xil_variable_map.csv   one row per unique path with category and DBC lookup result
    xil_variable_summary.md  counts per category / channel and unresolved messages

Usage:
    python analyze_xil_variables.py <library_dir> <dbc_signals_csv> <output_dir>
"""

import csv
import html
import os
import re
import sys
from collections import Counter, defaultdict

PATH_RE = re.compile(r"\(\)://[^'\"<>\r\n]+")
# helper leaves created by the dSPACE bus manager, not DBC signals
HELPER_SUFFIX = ("_Enable", "_dt", "_Length", "_ID", "_PeriodicalOn", "_CycleTime",
                 "_crc", "_MsgCounter", "_Counter", "_Send", "_Period", "_Trigger")


def load_dbc_index(csv_path):
    index = defaultdict(set)      # message -> dbc files
    sig_index = defaultdict(set)  # (message, signal) -> dbc files
    with open(csv_path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            index[row["message"]].add(row["dbc_file"])
            sig_index[(row["message"], row["signal"])].add(row["dbc_file"])
    return index, sig_index


def collect_paths(lib_dir):
    paths = defaultdict(set)
    for root, _dirs, files in os.walk(lib_dir):
        for fname in files:
            if not fname.lower().endswith(".tbx"):
                continue
            with open(os.path.join(root, fname), "r", encoding="utf-8", errors="replace") as handle:
                text = html.unescape(handle.read())
            for match in PATH_RE.findall(text):
                path = match.strip().rstrip("'\"\\ ")
                paths[path].add(fname[:8])
    return paths


def classify(path, msg_index, sig_index):
    parts = path[len("()://"):].split("/")
    if parts[0] == "BusSystems" and len(parts) >= 6:
        channel, message, direction, signal = parts[2], parts[3], parts[4], "/".join(parts[5:])
        if signal.endswith(HELPER_SUFFIX) and (message, signal) not in sig_index:
            kind = "bus_helper"
        elif (message, signal) in sig_index:
            kind = "bus_signal_in_dbc"
        elif message in msg_index:
            kind = "bus_message_in_dbc_signal_missing"
        else:
            kind = "bus_message_not_in_provided_dbc"
        dbc = ";".join(sorted(sig_index.get((message, signal), msg_index.get(message, []))))
        return kind, channel, message, direction, signal, dbc
    if parts[0] == "Model Root":
        area = parts[3] if len(parts) > 3 else ""
        return "hil_io_model", "", "/".join(parts[1:4]), "", "/".join(parts[4:]), area
    return "other", "", "", "", path, ""


def main():
    if len(sys.argv) != 4:
        print(__doc__)
        return 1
    lib_dir, csv_path, out_dir = (os.path.abspath(a) for a in sys.argv[1:])
    if not os.path.isdir(lib_dir) or not os.path.isfile(csv_path):
        print("Library directory or DBC csv not found")
        return 1
    os.makedirs(out_dir, exist_ok=True)
    msg_index, sig_index = load_dbc_index(csv_path)
    paths = collect_paths(lib_dir)

    rows = []
    for path, files in sorted(paths.items()):
        kind, channel, message, direction, signal, extra = classify(path, msg_index, sig_index)
        rows.append([path, kind, channel, message, direction, signal, extra, len(files)])

    with open(os.path.join(out_dir, "xil_variable_map.csv"), "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["xil_path", "category", "channel", "message_or_group", "direction",
                         "signal_or_leaf", "dbc_or_area", "used_in_blocks"])
        writer.writerows(rows)

    by_kind = Counter(r[1] for r in rows)
    by_channel = defaultdict(Counter)
    missing_msgs = defaultdict(set)
    io_areas = Counter()
    for r in rows:
        if r[1].startswith("bus"):
            by_channel[r[2]][r[1]] += 1
        if r[1] == "bus_message_not_in_provided_dbc":
            missing_msgs[r[2]].add(r[3])
        if r[1] == "hil_io_model":
            io_areas[r[6]] += 1

    md = ["# XIL variable cross-check", "", "Unique variable paths: %d" % len(rows), "",
          "## By category", ""]
    md += ["- %s: %d" % (k, v) for k, v in by_kind.most_common()]
    md += ["", "## Bus variables by channel", ""]
    for channel, counter in sorted(by_channel.items()):
        md.append("- %s: %s" % (channel, ", ".join("%s=%d" % kv for kv in counter.most_common())))
    md += ["", "## Messages not found in the provided DBCs (per channel)", ""]
    for channel, msgs in sorted(missing_msgs.items()):
        md.append("- %s (%d): %s" % (channel, len(msgs), ", ".join(sorted(msgs))))
    md += ["", "## HIL I/O model areas (need VT System / IO mapping)", ""]
    md += ["- %s: %d variables" % (k, v) for k, v in io_areas.most_common()]
    with open(os.path.join(out_dir, "xil_variable_summary.md"), "w", encoding="utf-8") as handle:
        handle.write("\n".join(md) + "\n")
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    sys.exit(main())
