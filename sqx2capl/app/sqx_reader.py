"""
sqx_reader.py - STEP 1 of the converter: read an AutomationDesk .sqx file.

An .sqx file is XML. This module turns it into a small, plain tree of `Block`
objects so that the rest of the tool never has to deal with XML.

What a block is
---------------
Every element <Block ...> in the file is one AutomationDesk block. We keep:

  name      "RT_WriteVariable_15", "Stimulate", "PreConditions", ...
  kind      the library block type, e.g. "RT_WriteVariable", "Wait", "Check_DTC_Status".
            Empty ("") for pure containers such as "Stimulate" or "PreConditions".
  enabled   False when the block has EnableMode="False" (switched off by the test author)
  params    the block parameters, e.g. {"VariableName": "si_sys_TcSen_bTermS", "Value": "0"}
  children  the blocks below it, in execution order

AutomationDesk stores text values in Python-2 style: u'text'. `unwrap()` removes that.
"""

import re
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from typing import Dict, List

XSI_TYPE = "{http://www.w3.org/2001/XMLSchema-instance}type"


def unwrap(value):
    """u'abc' -> abc   (None -> "")"""
    if value is None:
        return ""
    value = value.strip()
    m = re.fullmatch(r"u?'(.*)'", value, re.S)
    return m.group(1) if m else value


@dataclass
class Block:
    name: str
    kind: str
    xsi_type: str
    enabled: bool
    params: Dict[str, str] = field(default_factory=dict)
    children: List["Block"] = field(default_factory=list)

    @property
    def role(self):
        """Container name without trailing digits: 'Stimulate1' -> 'Stimulate'."""
        return re.sub(r"\d+$", "", self.name)

    def param(self, *names, default=""):
        """First parameter that exists, e.g. param('Intervall_Start', 'Interval_Start')."""
        for n in names:
            if n in self.params:
                return self.params[n]
        return default

    def find(self, role=None, kind=None):
        """First direct child with this role (container name) or kind (block type)."""
        for c in self.children:
            if (role and c.role == role) or (kind and c.kind == kind):
                return c
        return None


@dataclass
class Sequence:
    file_name: str          # GUID.sqx
    title: str              # e.g. "TSH14489 TC_F040_DiagOf_BRAKE_FE3_Speed_FA_FailSts_During_KeyOFF"
    test_blocks: List[Block]  # BCM_BEG_F175_Capturing_TestBlock*, in file order


def _params(element):
    out = {}
    for tag in ("InheritedDataObjects", "DataObjects"):
        for group in element.findall(tag):
            for dob in group.findall("DOB"):
                out[unwrap(dob.get("Name"))] = unwrap(dob.get("Value"))
    return out


def _children(element):
    """Blocks live in <SubSystems>, in execution order. An IfThenElse keeps its blocks one level
    deeper, in <If> and <Else>; they are listed after the IfThenElse's own SubSystems."""
    subs = list(element.findall("SubSystems"))
    for branch in ("If", "Else"):
        subs += [s for node in element.findall(branch) for s in node.findall("SubSystems")]
    return [_to_block(b) for sub in subs for b in sub.findall("Block")]


def _to_block(element):
    return Block(
        name=unwrap(element.get("Name")),
        kind=unwrap(element.get("CustomLibraryLink")).split(".")[-1],
        xsi_type=element.get(XSI_TYPE, ""),
        enabled=element.get("EnableMode") != "False",
        params=_params(element),
        children=_children(element),
    )


def read_sequence(path):
    root = ET.parse(path).getroot()
    return Sequence(
        file_name=path.name,
        title=unwrap(root.get("Name")) or path.stem,
        test_blocks=_children(root),
    )
