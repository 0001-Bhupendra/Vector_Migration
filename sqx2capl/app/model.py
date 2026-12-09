"""
model.py - the converted test module, before it is written as text.

converter.py fills these objects, capl_writer.py prints them. Keeping the two apart means
the "what does each block become" logic never mixes with the "how does the file look" logic.
"""

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class Line:
    """One line of CAPL inside a function.

    kind = "code"       a statement          ->   Sig_Write("TC_01", "x", 0);
           "commented"  a statement that is switched off because the label does not
                        exist on this project -> // Sig_Write(...);   // F244: not found - ...
           "comment"    plain comment (also used to show disabled source blocks)
    note = optional trailing comment
    """
    text: str
    kind: str = "code"
    note: str = ""


@dataclass
class TestCase:
    name: str                 # CAPL identifier, e.g. TC_03_Step
    title: str                # shown in the CANoe report
    lines: List[Line] = field(default_factory=list)


@dataclass
class Module:
    title: str
    source_file: str
    project: str
    file_stem: str = ""       # name of the .can file without extension
    constants: List[tuple] = field(default_factory=list)      # (name, value, comment)
    trackers: Dict[str, str] = field(default_factory=dict)    # label -> CAPL variable, ALL captured labels
    tracker_available: Dict[str, bool] = field(default_factory=dict)
    setup_lines: List[Line] = field(default_factory=list)     # SetupCapture() body
    test_cases: List[TestCase] = field(default_factory=list)  # TC_00 (pre) ... TC_99 (post)
