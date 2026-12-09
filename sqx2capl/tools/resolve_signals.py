"""Resolve dSPACE Signal_Mapping labels to actual DBC / LDF signals (and A2L variables for HW pins).

Used by build_pin_master.py. Standard library only.

Two database sets are resolved side by side:
  F244      : BH = F244 BH DBC, C1_CAN = F244 BODY DBC, C2_CAN = F244 ACCESS DBC
  F250 set  : BH = F244 BH DBC (BH DBC of the other projects not supplied),
              C1_CAN = F250 C1 DBC, C2_CAN = F250 C2 DBC   (F175/F175M/F167/F169M use C1/C2 too)
LIN channels use the F244 LDF files in both sets. dSPACE LIN token -> LDF file number was derived
from signal hit rates (LIN_4 -> LIN3, LIN11_BUS -> LIN4); the other tokens match their number.

Status values (per set):
  OK                       message and signal found under the dSPACE name
  OK (other message)       signal found, but in a different message of the same database
  OK (renamed, same ID)    message found in the other set, same CAN ID carries a different name here
  NOT FOUND                no such signal in the database
  RBS/IL (no DBC signal)   dSPACE helper leaf (_Enable, _crc, _MsgCounter, GlobalEnable ...)
  NO DB                    database for this channel not supplied
"""
import glob
import os
import re

HELPER_RE = re.compile(r"(^GlobalEnable$|_Enable$|_crc$|_CRC$|_MsgCounter|_CycleTime$|_Kickout$|_tmpsteplen$|_RAW_byte_\d+$|^Enable$)")

NETS = {
    # set name -> channel token -> (network label, file pattern)
    "F244": {
        "CAN": ("BH", "*F244_DBC*BH_CAN*.dbc"),
        "C1_CAN": ("BODY", "*F244_DBC*BODY_CAN*.dbc"),
        "C2_CAN": ("ACCESS", "*F244_DBC*ACCESS_CAN*.dbc"),
    },
    "F250": {
        "CAN": ("BH (F244 DBC)", "*F244_DBC*BH_CAN*.dbc"),
        "C1_CAN": ("C1", "*DB_SR_C1_CAN_F250*.dbc"),
        "C2_CAN": ("C2", "*DB_SR_C2_CAN_F250*.dbc"),
    },
}
LIN_TOKENS = {"LIN_1": 1, "LIN_4": 3, "LIN_5": 5, "LIN_6": 6, "LIN_8": 8, "LIN11_BUS": 4}


def _read(path):
    with open(path, "r", encoding="cp1252", errors="replace") as f:
        return f.read()


class Net:
    """One database: messages{name: {id, sigs{name:(start,len)}}} and byid{id: name}."""

    def __init__(self, label, path, kind):
        self.label, self.path, self.kind = label, path, kind
        self.file = os.path.basename(path)
        self.msgs, self.byid, self.sig_msgs = {}, {}, {}
        (self._dbc if kind == "dbc" else self._ldf)(_read(path))
        for m, d in self.msgs.items():
            for s in d["sigs"]:
                self.sig_msgs.setdefault(s, []).append(m)

    def _dbc(self, text):
        cur = None
        for line in text.splitlines():
            m = re.match(r"BO_\s+(\d+)\s+(\w+)\s*:\s*(\d+)", line)
            if m:
                raw = int(m.group(1))
                cur = {"id": raw & 0x1FFFFFFF, "ext": bool(raw & 0x80000000), "sigs": {}}
                self.msgs[m.group(2)] = cur
                self.byid[cur["id"]] = m.group(2)
                continue
            s = re.match(r"\s+SG_\s+(\w+)\s*(?:M|m\d+M?)?\s*:\s*(\d+)\|(\d+)@", line)
            if s and cur is not None:
                cur["sigs"][s.group(1)] = (int(s.group(2)), int(s.group(3)))

    def _ldf(self, text):
        for m in re.finditer(r"^\s*(\w+)\s*:\s*(0x[0-9A-Fa-f]+|\d+)\s*,\s*(\w+)\s*,\s*(\d+)\s*\{(.*?)\}", text, re.M | re.S):
            sigs = {s: (int(o), 0) for s, o in re.findall(r"(\w+)\s*,\s*(\d+)\s*;", m.group(5))}
            fid = int(m.group(2), 0)
            self.msgs[m.group(1)] = {"id": fid, "ext": False, "sigs": sigs}
            self.byid[fid] = m.group(1)

    def idtext(self, msg):
        i = self.msgs[msg]["id"]
        return f"0x{i:X}" + (" (ext)" if self.msgs[msg]["ext"] else "")


class Resolver:
    def __init__(self, db_dir, lin_tokens=None):
        """lin_tokens: {dSPACE LIN token: LDF number}, overrides LIN_TOKENS (e.g. {"LIN11_BUS": 4})."""
        self.db_dir = db_dir
        self.sets = {}
        lin = dict(LIN_TOKENS)
        lin.update(lin_tokens or {})
        for sname, chans in NETS.items():
            d = {}
            for tok, (label, pat) in chans.items():
                hits = sorted(glob.glob(os.path.join(db_dir, "**", pat), recursive=True))
                d[tok] = Net(label, hits[0], "dbc") if hits else None
            for tok, n in lin.items():
                hits = sorted(glob.glob(os.path.join(db_dir, "**", f"*BCM_LIN{n}.ldf"), recursive=True))
                d[tok] = Net(f"LIN{n}", hits[0], "ldf") if hits else None
            self.sets[sname] = d
        self.a2l = None
        a2l = sorted(glob.glob(os.path.join(db_dir, "**", "*.a2l"), recursive=True))
        if a2l:
            self.a2l_file = os.path.basename(a2l[0])
            self.a2l = re.findall(r"/begin MEASUREMENT\s+(\S+)", _read(a2l[0]))

    def _other(self, sname):
        return "F250" if sname == "F244" else "F244"

    def resolve(self, sname, token, msg, sig):
        """-> dict(net, file, msg, sig, id, status)"""
        net = self.sets[sname].get(token)
        if HELPER_RE.search(sig):
            return dict(net=net.label if net else "", file="", msg="", sig="", id="", status="RBS/IL (no DBC signal)")
        if net is None:
            return dict(net="", file="", msg="", sig="", id="", status="NO DB")

        def hit(m, status):
            return dict(net=net.label, file=net.file, msg=m, sig=sig, id=net.idtext(m), status=status)

        if msg in net.msgs and sig in net.msgs[msg]["sigs"]:
            return hit(msg, "OK")
        # same ID in this DB as the message in the other set (renamed message)
        ref = self.sets[self._other(sname)].get(token)
        if ref and msg in ref.msgs:
            other = net.byid.get(ref.msgs[msg]["id"])
            if other and sig in net.msgs[other]["sigs"]:
                return hit(other, "OK (renamed, same ID)")
        cands = net.sig_msgs.get(sig, [])
        if cands:
            res = hit(cands[0], "OK (other message)")
            if len(cands) > 1:
                res["msg"] = " | ".join(cands[:3])
                res["id"] = " | ".join(net.idtext(c) for c in cands[:3])
            return res
        return dict(net=net.label, file=net.file, msg="", sig="", id="", status="NOT FOUND")

    def a2l_match(self, names):
        """best A2L measurement for any of the given SW signal names (case-insensitive substring)."""
        if not self.a2l:
            return ""
        out = []
        for n in names:
            if not n or len(n) < 5:
                continue
            nl = n.lower()
            hits = sorted((m for m in self.a2l if nl in m.lower()), key=len)
            good = [h for h in hits if not re.search(r"(_INIT|_suspend|hidden_fault|_p_mwb)", h)]
            out.extend((good or hits)[:2])
        return " | ".join(dict.fromkeys(out))


def parse_label(path):
    """()://BusSystems/CAN/<token>/<MSG>/<TX|RX>/<Signal>  ->  (kind, token, msg, dir, sig) or None"""
    if "BusSystems" not in path:
        return None
    seg = path.split("BusSystems/")[-1].split("/")
    if len(seg) == 4:  # e.g. CAN/CAN/GlobalEnable (no message level)
        return seg[0], seg[1], "", "", "/".join(seg[2:])
    if len(seg) < 5:
        return None
    return seg[0], seg[1], seg[2], seg[3], "/".join(seg[4:])
