"""Build the master pin table (CSV) for the VT System from the BCM HSI/pin-list workbook.

Sources (read-only):
  - HSI xlsx: sheets pininfo, DOUT, DIN, AIN
  - optional dSPACE Signal_Mapping.py: links dSPACE HIL I/O paths to pins

Output (in --out): BCM_Pin_Master.xlsx with sheets
  - VT_Channels   pins that need a VT channel (vt_channel = name to use on the VT card)
  - Other_Pins    supply / bus / not connected pins (no VT channel needed)
  - dSPACE_Link   dSPACE HIL I/O path -> pin match (incl. unmatched, to be reviewed)
  - Bus_Signals   (with --db-dir) every dSPACE bus label -> actual DBC/LDF signal, message, ID, status
Use --csv to additionally write the full flat table as CSV.

vt_channel rules (valid CAPL/system-variable identifier, unique, ASCII):
  - taken from the pin name (e.g. O_S_TRNKL_NEG)
  - NC / GND / duplicate names get the pin number appended (NC_A01, GND_B01)

No third-party packages required (xlsx is parsed with zipfile).
"""
import argparse
import csv
import html
import os
import re
import sys
import zipfile
from collections import Counter, defaultdict
from xml.sax.saxutils import escape

from resolve_signals import Resolver, parse_label
NS_PREFIX = "HIL"
MAX_NAME_LEN = 60

# I/O types that need a HIL/VT channel (others are supply, bus or not connected)
VT_ROLE = {
    "HS": "load_measure",
    "LS": "load_measure",
    "H/2B": "load_measure",
    "H/2B / HB": "load_measure",
    "DIN": "drive_digital",
    "AIN": "drive_analog",
    "AIN AC": "drive_analog",
    "AOUT": "measure_analog",
    "PSI5": "bus_psi5",
    "LIN": "bus_lin",
    "CAN": "bus_can",
    "SUP BCM": "supply",
    "SUP EXT": "supply",
    "NC": "not_connected",
}
VT_USED_ROLES = {"load_measure", "drive_digital", "drive_analog", "measure_analog"}


# ---------------------------------------------------------------- xlsx reader
class Workbook:
    def __init__(self, path):
        self.z = zipfile.ZipFile(path)
        raw = self.z.read("xl/sharedStrings.xml").decode("utf-8") if "xl/sharedStrings.xml" in self.z.namelist() else ""
        self.ss = [
            html.unescape("".join(re.findall(r"<t[^>]*>(.*?)</t>", si, re.S)))
            for si in re.findall(r"<si>(.*?)</si>", raw, re.S)
        ]
        wb = self.z.read("xl/workbook.xml").decode("utf-8")
        rels = {}
        for tag in re.findall(r"<Relationship [^>]*>", self.z.read("xl/_rels/workbook.xml.rels").decode("utf-8")):
            rid = re.search(r'Id="([^"]+)"', tag).group(1)
            tgt = re.search(r'Target="([^"]+)"', tag).group(1)
            rels[rid] = tgt
        self.sheets = {}
        for tag in re.findall(r"<sheet [^>]*>", wb):
            name = html.unescape(re.search(r'name="([^"]+)"', tag).group(1))
            rid = re.search(r'r:id="([^"]+)"', tag).group(1)
            tgt = rels[rid].lstrip("/")
            self.sheets[name] = tgt if tgt.startswith("xl/") else "xl/" + tgt

    def rows(self, sheet):
        x = self.z.read(self.sheets[sheet]).decode("utf-8")
        out = []
        for r in re.findall(r"<row [^>]*>(.*?)</row>", x, re.S):
            row = {}
            for m in re.finditer(r'<c r="([A-Z]+)\d+"([^>]*?)(?:/>|>(.*?)</c>)', r, re.S):
                col, attr, body = m.groups()
                if not body:
                    continue
                v = re.search(r"<v>(.*?)</v>", body, re.S)
                if 't="s"' in attr and v:
                    val = self.ss[int(v.group(1))]
                elif v:
                    val = html.unescape(v.group(1))
                else:
                    t = re.search(r"<t[^>]*>(.*?)</t>", body, re.S)
                    val = html.unescape(t.group(1)) if t else ""
                val = val.replace("\r", " ").replace("\n", " ").strip()
                if val != "":
                    row[col] = val
            if row:
                out.append(row)
        return out


# ---------------------------------------------------------------- helpers
def norm_pin(p):
    """A1 -> A01"""
    m = re.fullmatch(r"([A-Z])(\d{1,2})", p.strip())
    return f"{m.group(1)}{int(m.group(2)):02d}" if m else p.strip()


def clean(v):
    return "" if v in (None, "-") else v


def ident(name):
    s = re.sub(r"[^0-9A-Za-z_]", "_", name.strip())
    s = re.sub(r"_+", "_", s).strip("_")
    if not s or s[0].isdigit():
        s = "P_" + s
    return s[:MAX_NAME_LEN]


def key(name):
    return re.sub(r"[^0-9a-z]", "", name.lower())


def read_pininfo(wb):
    pins = {}
    for r in wb.rows("pininfo"):
        pin = r.get("E", "")
        if not re.fullmatch(r"[A-Z]\d{2}", pin):
            continue
        pins[pin] = {
            "pin": pin,
            "connector": pin[0],
            "pin_size": clean(r.get("F", "")),
            "io_type": clean(r.get("H", "")),
            "driver": clean(r.get("J", "")),
            "pwm": clean(r.get("M", "")),
            "terminal": clean(r.get("N", "")),
            "net_name": clean(r.get("O", "")),
            "ref_des": clean(r.get("R", "")),
            "feedback": clean(r.get("S", "")),
            "pin_name": clean(r.get("W", "")) or "NC",
            "pin_function": clean(r.get("X", "")),
            "rated_current": clean(r.get("AB", "")),
            "description": clean(r.get("AC", "")),
        }
    return pins


def read_dout(wb):
    d = {}
    for r in wb.rows("DOUT"):
        pin = r.get("A", "")
        if not re.fullmatch(r"[A-Z]\d{2}", pin):
            continue
        d[pin] = {
            "sw_signal": clean(r.get("C", "")),
            "load_min_A": clean(r.get("H", "")),
            "load_max_A": clean(r.get("I", "")),
            "inrush_max_A": clean(r.get("J", "")),
            "inrush_ms": clean(r.get("K", "")),
            "filter_tau_ms": clean(r.get("N", "")),
            "undercurrent_min_A": clean(r.get("Q", "")),
            "undercurrent_typ_A": clean(r.get("R", "")),
            "undercurrent_max_A": clean(r.get("S", "")),
            "overcurrent_min_A": clean(r.get("W", "")),
            "overcurrent_typ_A": clean(r.get("X", "")),
            "overcurrent_max_A": clean(r.get("Y", "")),
            "pwm_hz": clean(r.get("AH", "")),
        }
    return d


def read_din(wb):
    d = {}
    for r in wb.rows("DIN"):
        pin = r.get("A", "")
        if not re.fullmatch(r"[A-Z]\d{2}", pin):
            continue
        d[pin] = {
            "sw_signal": clean(r.get("C", "")),
            "din_kind": clean(r.get("F", "")),
            "thr1_pct": clean(r.get("G", "")),
            "thr2_pct": clean(r.get("H", "")),
            "thr3_pct": clean(r.get("I", "")),
            "hyst_pct": clean(r.get("J", "")),
        }
    return d


def read_ain(wb):
    d = {}
    for r in wb.rows("AIN"):
        pin = r.get("A", "")
        if re.fullmatch(r"[A-Z]\d{2}", pin):
            d[pin] = {"sw_signal": clean(r.get("C", "")), "equivalence": clean(r.get("F", ""))}
    return d


def assign_vt_channels(pins):
    counts = Counter(ident(p["pin_name"]) for p in pins.values())
    used = set()
    for pin in sorted(pins):
        p = pins[pin]
        base = ident(p["pin_name"])
        if p["pin_name"] in ("NC", "GND") or counts[base] > 1:
            name = ident(f"{base}_{pin}")
        else:
            name = base
        while name in used:
            name += "_x"
        used.add(name)
        p["vt_channel"] = name
        p["sysvar"] = f"{NS_PREFIX}::{name}"
        p["vt_role"] = VT_ROLE.get(p["io_type"], "unknown")
        p["vt_required"] = "Y" if p["vt_role"] in VT_USED_ROLES else "N"


# ---------------------------------------------------------------- dSPACE link
def load_dspace_io(sm_path):
    ns = {}
    with open(sm_path, encoding="latin-1") as f:
        exec(f.read(), ns)
    sm = ns["Signal_Mapping"]
    items = []
    for label, path in sm.items():
        if "IOUserInterface" not in path:
            continue
        seg = path.split("/")
        group = seg[5] if len(seg) > 5 else ""
        pinseg = seg[6] if len(seg) > 6 else ""
        tail = "/".join(seg[7:])
        items.append((label, path, group, pinseg, tail))
    return items


def link_dspace(pins, dout, din, ain, items):
    by_name = defaultdict(list)
    for pin, p in pins.items():
        for n in (p["net_name"], p["pin_name"], p["ref_des"]):
            if n:
                by_name[key(n)].append(pin)
        for src in (dout.get(pin), din.get(pin), ain.get(pin)):
            if src and src.get("sw_signal"):
                by_name[key(src["sw_signal"])].append(pin)

    links = []
    for label, path, group, pinseg, tail in items:
        base, _, kind = pinseg.partition("@")
        pin, how = "", "unmatched"
        m = re.match(r"([A-Z]\d{1,2})_", base)
        if m and norm_pin(m.group(1)) in pins:
            pin, how = norm_pin(m.group(1)), "pin_prefix"
        else:
            cands = sorted(set(by_name.get(key(base), [])))
            if len(cands) == 1:
                pin, how = cands[0], "name"
            elif len(cands) > 1:
                how = "ambiguous:" + "|".join(cands)
        links.append({"label": label, "dspace_path": path, "group": group,
                      "dspace_item": pinseg, "dspace_kind": kind or tail,
                      "pin": pin, "match": how})
    return links


# ---------------------------------------------------------------- xlsx writer
def _col(n):
    s = ""
    n += 1
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def _cell(ref, v, style):
    if v is None or v == "":
        return f'<c r="{ref}" s="{style}"/>'
    if isinstance(v, (int, float)):
        return f'<c r="{ref}" s="{style}"><v>{v}</v></c>'
    return f'<c r="{ref}" s="{style}" t="inlineStr"><is><t xml:space="preserve">{escape(str(v))}</t></is></c>'


NS = 'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"'
STYLES = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    f'<styleSheet {NS}>'
    '<fonts count="2"><font><sz val="10"/><name val="Calibri"/></font>'
    '<font><b/><sz val="10"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font></fonts>'
    '<fills count="9"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill>'
    '<fill><patternFill patternType="solid"><fgColor rgb="FF1F3864"/></patternFill></fill>'
    '<fill><patternFill patternType="solid"><fgColor rgb="FFFFF2CC"/></patternFill></fill>'
    '<fill><patternFill patternType="solid"><fgColor rgb="FFC55A11"/></patternFill></fill>'
    '<fill><patternFill patternType="solid"><fgColor rgb="FFE2EFDA"/></patternFill></fill>'
    '<fill><patternFill patternType="solid"><fgColor rgb="FFFFE699"/></patternFill></fill>'
    '<fill><patternFill patternType="solid"><fgColor rgb="FFFFC7CE"/></patternFill></fill>'
    '<fill><patternFill patternType="solid"><fgColor rgb="FFEDEDED"/></patternFill></fill></fills>'
    '<borders count="2"><border><left/><right/><top/><bottom/><diagonal/></border>'
    '<border><left style="thin"><color rgb="FFBFBFBF"/></left><right style="thin"><color rgb="FFBFBFBF"/></right>'
    '<top style="thin"><color rgb="FFBFBFBF"/></top><bottom style="thin"><color rgb="FFBFBFBF"/></bottom><diagonal/></border></borders>'
    '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
    '<cellXfs count="9"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>'
    '<xf numFmtId="0" fontId="1" fillId="2" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf>'
    '<xf numFmtId="0" fontId="0" fillId="0" borderId="1" xfId="0" applyBorder="1" applyAlignment="1"><alignment vertical="top"/></xf>'
    '<xf numFmtId="0" fontId="0" fillId="3" borderId="1" xfId="0" applyFill="1" applyBorder="1"/>'
    '<xf numFmtId="0" fontId="1" fillId="4" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf>'
    + "".join(f'<xf numFmtId="0" fontId="0" fillId="{f}" borderId="1" xfId="0" applyFill="1" applyBorder="1" applyAlignment="1"><alignment vertical="top"/></xf>' for f in (5, 6, 7, 8))
    + '</cellXfs></styleSheet>'
)
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PKG = "http://schemas.openxmlformats.org/package/2006/relationships"
HEAD = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'


def write_xlsx(path, sheets):
    """sheets: list of dict(name, headers, rows, widths, input_cols, freeze_cols).
    Cell styles: 1 header, 2 body, 3 body input (yellow), 4 header input (orange),
    5 green, 6 amber, 7 red, 8 grey. Optional sheet key style_fn(col, value) -> style or None."""
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        ct = ('<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
              '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
              '<Default Extension="xml" ContentType="application/xml"/>'
              '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
              '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>')
        ct += "".join(f'<Override PartName="/xl/worksheets/sheet{i+1}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' for i in range(len(sheets)))
        z.writestr("[Content_Types].xml", HEAD + ct + "</Types>")
        z.writestr("_rels/.rels", HEAD + f'<Relationships xmlns="{PKG}"><Relationship Id="rId1" Type="{REL}/officeDocument" Target="xl/workbook.xml"/></Relationships>')
        wb = "".join(f'<sheet name="{escape(s["name"])}" sheetId="{i+1}" r:id="rId{i+1}"/>' for i, s in enumerate(sheets))
        z.writestr("xl/workbook.xml", HEAD + f'<workbook {NS} xmlns:r="{REL}"><sheets>{wb}</sheets></workbook>')
        rel = "".join(f'<Relationship Id="rId{i+1}" Type="{REL}/worksheet" Target="worksheets/sheet{i+1}.xml"/>' for i in range(len(sheets)))
        rel += f'<Relationship Id="rId{len(sheets)+1}" Type="{REL}/styles" Target="styles.xml"/>'
        z.writestr("xl/_rels/workbook.xml.rels", HEAD + f'<Relationships xmlns="{PKG}">{rel}</Relationships>')
        z.writestr("xl/styles.xml", STYLES)
        for i, s in enumerate(sheets):
            inp = s.get("input_cols", set())
            n = len(s["headers"])
            fc = s.get("freeze_cols", 2)
            sel = ' tabSelected="1"' if i == 0 else ""
            x = [HEAD, f'<worksheet {NS}>',
                 f'<sheetViews><sheetView workbookViewId="0"{sel}>'
                 f'<pane xSplit="{fc}" ySplit="1" topLeftCell="{_col(fc)}2" activePane="bottomRight" state="frozen"/></sheetView></sheetViews>',
                 '<sheetFormatPr defaultRowHeight="13.5"/><cols>']
            for c, w in enumerate(s["widths"]):
                x.append(f'<col min="{c+1}" max="{c+1}" width="{w}" customWidth="1"/>')
            x.append('</cols><sheetData><row r="1" ht="30" customHeight="1">')
            x.extend(_cell(f"{_col(c)}1", h, 4 if c in inp else 1) for c, h in enumerate(s["headers"]))
            x.append("</row>")
            for r, row in enumerate(s["rows"], start=2):
                x.append(f'<row r="{r}">')
                sf = s.get("style_fn")
                x.extend(_cell(f"{_col(c)}{r}", v, (sf(c, v) if sf else None) or (3 if c in inp else 2))
                         for c, v in enumerate(row))
                x.append("</row>")
            x.append(f'</sheetData><autoFilter ref="A1:{_col(n-1)}{len(s["rows"])+1}"/></worksheet>')
            z.writestr(f"xl/worksheets/sheet{i+1}.xml", "".join(x))


def num(v):
    """'2.2000000000000002' -> 2.2 ; non-numeric text stays text"""
    try:
        f = float(v)
    except (TypeError, ValueError):
        return v or ""
    f = float(f"{f:.4g}")
    return int(f) if f == int(f) else f


ROLE_TEXT = {
    "load_measure": "Output load (ECU drives, HIL measures)",
    "drive_digital": "Input - digital (HIL drives)",
    "drive_analog": "Input - analog (HIL drives)",
    "measure_analog": "Output - analog (HIL measures)",
    "supply": "Supply / GND",
    "bus_lin": "LIN",
    "bus_can": "CAN",
    "bus_psi5": "PSI5",
    "not_connected": "Not connected",
}


def _words(s):
    return {t for t in re.split(r"[^a-z0-9]+", s.lower()) if len(t) > 2}


def is_spare(r):
    return r["pin_name"] in ("NC", "-", "")


def build_bus_rows(sm_path, resolver):
    """One row per dSPACE bus label with the actual DBC/LDF signal for both database sets."""
    ns = {}
    with open(sm_path, encoding="latin-1") as f:
        exec(f.read(), ns)
    out = []
    for label, path in ns["Signal_Mapping"].items():
        t = parse_label(path)
        if not t:
            continue
        _kind, tok, msg, d, sig = t
        fm = re.search(r"F\d{3}", label)
        a = resolver.resolve("F244", tok, msg, sig)
        b = resolver.resolve("F250", tok, msg, sig)
        out.append([label, fm.group(0) if fm else "", tok, msg, sig, d,
                    a["net"], a["msg"], a["sig"], a["id"], a["status"], a["file"],
                    b["net"], b["msg"], b["sig"], b["id"], b["status"], b["file"]])
    out.sort(key=lambda r: (r[2], r[3], r[4]))
    return out


STATUS_STYLE = {"OK": 5, "OK (other message)": 6, "OK (renamed, same ID)": 6, "NOT FOUND": 7,
                "RBS/IL (no DBC signal)": 8, "NO DB": 8}


def build_sheets(rows, links, bus_rows=None):
    vt = [r for r in rows if r["vt_required"] == "Y"]
    other = [r for r in rows if r["vt_required"] != "Y"]
    h_vt = ["Pin", "VT channel name", "Role", "I/O type", "Pin function", "Driver", "Terminal",
            "Load min [A]", "Load max [A]", "Under-current typ [A]", "Over-current typ [A]", "PWM [Hz]",
            "SW signal (HSI)", "A2L variable (name match)",
            "dSPACE item (old)", "VT module", "VT slot / channel", "Note"]
    rows_vt = [[r["pin"], r["vt_channel"], ROLE_TEXT.get(r["vt_role"], r["vt_role"]), r["io_type"],
                r["pin_function"] or r["description"], r["driver"], r["terminal"],
                num(r.get("load_min_A")), num(r.get("load_max_A")),
                num(r.get("undercurrent_typ_A")), num(r.get("overcurrent_typ_A")),
                num(r.get("pwm_hz") or r.get("pwm")), r.get("sw_signal", ""), r.get("a2l", ""),
                r["dspace_items"], "", "",
                "Spare channel: no function in F244 pin list" if is_spare(r) else ""] for r in vt]
    h_ot = ["Pin", "Pin name", "Role", "I/O type", "Pin function"]
    rows_ot = [[r["pin"], r["pin_name"], ROLE_TEXT.get(r["vt_role"], r["vt_role"]), r["io_type"], r["pin_function"]] for r in other]
    sheets = [
        dict(name="VT_Channels", headers=h_vt, rows=rows_vt, freeze_cols=2, input_cols={15, 16},
             widths=[6, 24, 30, 11, 42, 22, 14, 9, 9, 11, 11, 8, 22, 44, 40, 12, 14, 38]),
        dict(name="Other_Pins", headers=h_ot, rows=rows_ot, freeze_cols=2, widths=[6, 22, 30, 11, 50]),
    ]
    if links:
        h_l = ["dSPACE item (old)", "Pin", "VT channel name", "F244 pin name", "F244 pin function",
               "Match", "Review", "dSPACE group", "si_/so_ label", "DBC / LDF signal", "Feature",
               "Bus signals of same feature"]
        fcount = Counter(b[1] for b in (bus_rows or []) if b[1])
        byp = {r["pin"]: r for r in rows}
        seen, rows_l = set(), []
        for l in sorted(links, key=lambda l: (l["pin"] == "", l["pin"], l["label"])):
            k = (l["dspace_item"], l["pin"], l["label"])
            if k in seen:
                continue
            seen.add(k)
            kind = l["match"].split(":")[0]
            m = {"pin_prefix": "pin number", "name": "by name", "unmatched": "none"}.get(kind, l["match"])
            p = byp.get(l["pin"])
            if not p:
                review = "ASSIGN MANUALLY"
            elif is_spare(p):
                review = "CHECK: pin has no function in F244 pin list"
            elif kind == "name":
                review = "CHECK: matched by name only"
            elif not (_words(l["dspace_item"]) & _words(f'{p["pin_function"]} {p["description"]} {p["pin_name"]}')):
                review = "CHECK: F244 function differs from dSPACE item"
            else:
                review = "OK"
            fm = re.search(r"F\d{3}", l["label"] + " " + l["dspace_item"])
            feat = fm.group(0) if fm else ""
            nb = fcount.get(feat, 0)
            rows_l.append([l["dspace_item"], l["pin"], p["vt_channel"] if p else "", p["pin_name"] if p else "",
                           (p["pin_function"] or p["description"]) if p else "", m, review, l["group"], l["label"],
                           "none - physical HIL pin, not a bus signal", feat,
                           f"{nb} - filter Bus_Signals on {feat}" if nb else ""])
        rows_l.sort(key=lambda r: (r[6] == "OK", r[6], r[1]))
        sheets.append(dict(name="dSPACE_Link", headers=h_l, rows=rows_l, freeze_cols=1, input_cols={1},
                           style_fn=lambda c, v: 8 if c == 9 else None,
                           widths=[44, 6, 24, 20, 36, 12, 44, 18, 54, 34, 9, 32]))
    if bus_rows:
        h_b = ["dSPACE label", "Feature", "dSPACE channel", "dSPACE message", "dSPACE signal", "HIL dir",
               "F244 network", "F244 message (DBC/LDF)", "F244 signal (DBC/LDF)", "F244 ID", "F244 status", "F244 database file",
               "F250-set network", "F250-set message", "F250-set signal", "F250-set ID", "F250-set status", "F250-set database file"]
        sheets.append(dict(name="Bus_Signals", headers=h_b, rows=bus_rows, freeze_cols=1,
                           style_fn=lambda c, v: STATUS_STYLE.get(v) if c in (10, 16) else None,
                           widths=[46, 8, 12, 28, 34, 7, 12, 30, 34, 14, 22, 36, 14, 30, 34, 14, 22, 36]))
    return sheets


# ---------------------------------------------------------------- output
PIN_COLUMNS = [
    "pin", "connector", "vt_channel", "sysvar", "vt_role", "vt_required", "vt_module", "vt_slot_channel",
    "pin_name", "io_type", "pin_function", "description", "driver", "terminal", "net_name",
    "feedback", "ref_des", "pin_size", "rated_current", "pwm",
    "sw_signal", "din_kind", "thr1_pct", "thr2_pct", "thr3_pct", "hyst_pct",
    "load_min_A", "load_max_A", "inrush_max_A", "inrush_ms", "filter_tau_ms",
    "undercurrent_min_A", "undercurrent_typ_A", "undercurrent_max_A",
    "overcurrent_min_A", "overcurrent_typ_A", "overcurrent_max_A", "pwm_hz",
    "dspace_items", "dspace_labels",
]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--xlsx", required=True, help="BCM HSI / pin list workbook")
    ap.add_argument("--signal-mapping", help="dSPACE Signal_Mapping.py (optional, adds dSPACE link)")
    ap.add_argument("--out", required=True, help="output directory")
    ap.add_argument("--db-dir", help="folder searched recursively for DBC/LDF/A2L (adds Bus_Signals sheet and A2L column)")
    ap.add_argument("--csv", action="store_true", help="also write the full flat CSV tables")
    a = ap.parse_args()

    wb = Workbook(a.xlsx)
    pins = read_pininfo(wb)
    dout, din, ain = read_dout(wb), read_din(wb), read_ain(wb)
    assign_vt_channels(pins)

    links = []
    if a.signal_mapping:
        links = link_dspace(pins, dout, din, ain, load_dspace_io(a.signal_mapping))
    per_pin_items = defaultdict(set)
    per_pin_labels = defaultdict(set)
    for l in links:
        if l["pin"]:
            per_pin_items[l["pin"]].add(l["dspace_item"])
            per_pin_labels[l["pin"]].add(l["label"])

    resolver, bus_rows = None, None
    if a.db_dir and a.signal_mapping:
        resolver = Resolver(a.db_dir)
        bus_rows = build_bus_rows(a.signal_mapping, resolver)

    os.makedirs(a.out, exist_ok=True)
    rows = []
    for pin in sorted(pins):
        p = dict(pins[pin])
        for src in (dout.get(pin), din.get(pin), ain.get(pin)):
            if src:
                for k, v in src.items():
                    if not p.get(k):
                        p[k] = v
        p["vt_module"] = ""
        p["vt_slot_channel"] = ""
        p["a2l"] = resolver.a2l_match([p.get("sw_signal", "")]) if resolver else ""
        p["dspace_items"] = ";".join(sorted(per_pin_items.get(pin, [])))
        p["dspace_labels"] = ";".join(sorted(per_pin_labels.get(pin, [])))
        rows.append(p)

    write_xlsx(os.path.join(a.out, "BCM_Pin_Master.xlsx"), build_sheets(rows, links, bus_rows))

    if a.csv:
        with open(os.path.join(a.out, "BCM_pin_master.csv"), "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=PIN_COLUMNS, extrasaction="ignore", delimiter=";")
            w.writeheader()
            w.writerows(rows)
        if links:
            with open(os.path.join(a.out, "BCM_pin_dspace_link.csv"), "w", newline="", encoding="utf-8-sig") as f:
                w = csv.DictWriter(f, fieldnames=["label", "pin", "match", "group", "dspace_item", "dspace_kind", "dspace_path"], delimiter=";")
                w.writeheader()
                w.writerows(sorted(links, key=lambda l: (l["pin"] == "", l["pin"], l["label"])))

    names = [r["vt_channel"] for r in rows]
    assert len(names) == len(set(names)), "vt_channel not unique"
    print(f"pins: {len(rows)}  vt_required: {sum(r['vt_required']=='Y' for r in rows)}")
    print("roles:", dict(Counter(r["vt_role"] for r in rows)))
    if links:
        print("dSPACE I/O paths:", len(links), dict(Counter(l["match"].split(":")[0] for l in links)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
