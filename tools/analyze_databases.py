"""Summarize the Vector-side databases of the F175 library.

Reads DBC, LDF, A2L and CDD files from a directory and writes:
  database_summary.md   overview per file
  dbc_signals.csv       channel-file, message, id, signal (used for XIL cross-check)
  cdd_diaginst.txt      diagnostic instance qualifiers of the CDD (CAPL: diagRequest NBC.<qualifier>)
  a2l_measurements.txt  XCP measurement names of the A2L

Usage:
    python analyze_databases.py <database_dir> <output_dir>
"""

import csv
import os
import re
import sys
import xml.etree.ElementTree as ET

BO_RE = re.compile(r"^BO_\s+(\d+)\s+(\w+)\s*:\s*(\d+)\s+(\w+)", re.M)
SG_RE = re.compile(r"^\s+SG_\s+(\w+)\s*(?:m\d+|M)?\s*:", re.M)
BA_CYCLE_RE = re.compile(r'^BA_\s+"GenMsgCycleTime"\s+BO_\s+(\d+)\s+(\d+);', re.M)


def read_text(path):
    with open(path, "r", encoding="cp1252", errors="replace") as handle:
        return handle.read()


def parse_dbc(path):
    text = read_text(path)
    messages = []
    pos = [(m.start(), m) for m in BO_RE.finditer(text)]
    cycles = {int(m.group(1)): int(m.group(2)) for m in BA_CYCLE_RE.finditer(text)}
    for idx, (start, match) in enumerate(pos):
        end = pos[idx + 1][0] if idx + 1 < len(pos) else len(text)
        body = text[start:end]
        signals = SG_RE.findall(body)
        msg_id = int(match.group(1))
        messages.append({
            "id": msg_id, "name": match.group(2), "dlc": int(match.group(3)),
            "sender": match.group(4), "cycle": cycles.get(msg_id), "signals": signals,
        })
    return messages


def parse_ldf(path):
    text = read_text(path)
    speed = re.search(r"LIN_speed\s*=\s*([\d\.]+)", text)
    master = re.search(r"Master:\s*(\w+)", text)
    slaves = re.search(r"Slaves:\s*([^;]+);", text)
    frames_block = re.search(r"Frames\s*\{(.*?)\n\}", text, re.S)
    frames = re.findall(r"^\s*(\w+)\s*:\s*(0x[0-9A-Fa-f]+|\d+)\s*,\s*(\w+)\s*,\s*(\d+)",
                        frames_block.group(1), re.M) if frames_block else []
    signals_block = re.search(r"Signals\s*\{(.*?)\n\}", text, re.S)
    signals = re.findall(r"^\s*(\w+)\s*:", signals_block.group(1), re.M) if signals_block else []
    return {
        "speed": speed.group(1) if speed else "?",
        "master": master.group(1) if master else "?",
        "slaves": [s.strip() for s in slaves.group(1).split(",")] if slaves else [],
        "frames": frames, "signals": signals,
    }


def parse_a2l(path):
    text = read_text(path)
    names = re.findall(r"/begin MEASUREMENT\s+(\S+)", text)
    return {
        "measurements": names,
        "characteristics": len(re.findall(r"/begin CHARACTERISTIC", text)),
        "xcp_can": len(re.findall(r"XCP_ON_CAN", text)),
        "xcp_tcp": len(re.findall(r"XCP_ON_TCP_IP", text)),
        "xcp_udp": len(re.findall(r"XCP_ON_UDP_IP", text)),
        "events": re.findall(r'/begin EVENT\s+"([^"]*)"', text),
        "version": (re.search(r"ASAP2_VERSION\s+(\d+\s+\d+)", text) or [None, "?"])[1],
    }


def parse_cdd(path):
    ecu = ""
    inst = []
    protocol = []
    for _ev, elem in ET.iterparse(path, events=("end",)):
        if elem.tag == "DIAGINST":
            qual = elem.findtext("QUAL")
            if qual:
                inst.append(qual)
        elif elem.tag == "PROTOCOLSERVICE":
            qual = elem.findtext("QUAL")
            if qual:
                protocol.append(qual)
        elif elem.tag == "ECU" and not ecu:
            ecu = elem.findtext("QUAL") or ""
    return ecu, inst, protocol


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        return 1
    src = os.path.abspath(sys.argv[1])
    out = os.path.abspath(sys.argv[2])
    if not os.path.isdir(src):
        print("Directory not found: %s" % src)
        return 1
    os.makedirs(out, exist_ok=True)
    md = ["# Database summary", ""]

    md += ["## DBC files", "", "| File | Messages | Signals | Nodes (senders) |", "|---|---|---|---|"]
    with open(os.path.join(out, "dbc_signals.csv"), "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["dbc_file", "message", "id_dec", "id_hex", "dlc", "sender", "cycle_ms", "signal"])
        for fname in sorted(os.listdir(src)):
            if fname.lower().endswith(".dbc"):
                msgs = parse_dbc(os.path.join(src, fname))
                senders = sorted({m["sender"] for m in msgs})
                md.append("| %s | %d | %d | %s |" % (
                    fname, len(msgs), sum(len(m["signals"]) for m in msgs), ", ".join(senders)))
                for msg in msgs:
                    for sig in msg["signals"]:
                        writer.writerow([fname, msg["name"], msg["id"], "0x%X" % msg["id"],
                                         msg["dlc"], msg["sender"], msg["cycle"] or "", sig])

    md += ["", "## LDF files", "", "| File | Speed | Master | Slaves | Frames | Signals |", "|---|---|---|---|---|---|"]
    for fname in sorted(os.listdir(src)):
        if fname.lower().endswith(".ldf"):
            info = parse_ldf(os.path.join(src, fname))
            md.append("| %s | %s kbit/s | %s | %s | %d | %d |" % (
                fname, info["speed"], info["master"], ", ".join(info["slaves"]),
                len(info["frames"]), len(info["signals"])))

    for fname in sorted(os.listdir(src)):
        if fname.lower().endswith(".a2l"):
            info = parse_a2l(os.path.join(src, fname))
            md += ["", "## A2L: %s" % fname, "",
                   "- ASAP2 version: %s" % info["version"],
                   "- Measurements: %d, characteristics: %d" % (len(info["measurements"]), info["characteristics"]),
                   "- XCP transport entries: CAN=%d, TCP/IP=%d, UDP/IP=%d" % (info["xcp_can"], info["xcp_tcp"], info["xcp_udp"]),
                   "- Events: %s" % ", ".join(info["events"])]
            with open(os.path.join(out, "a2l_measurements.txt"), "w", encoding="utf-8") as handle:
                handle.write("\n".join(info["measurements"]))

    for fname in sorted(os.listdir(src)):
        if fname.lower().endswith(".cdd"):
            ecu, inst, protocol = parse_cdd(os.path.join(src, fname))
            md += ["", "## CDD: %s" % fname, "",
                   "- ECU qualifier: `%s`" % ecu,
                   "- Diagnostic instances: %d" % len(inst),
                   "- Protocol services: %s" % ", ".join(protocol[:60])]
            with open(os.path.join(out, "cdd_diaginst.txt"), "w", encoding="utf-8") as handle:
                handle.write("\n".join(inst))

    with open(os.path.join(out, "database_summary.md"), "w", encoding="utf-8") as handle:
        handle.write("\n".join(md) + "\n")
    print("Done. Output in %s" % out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
