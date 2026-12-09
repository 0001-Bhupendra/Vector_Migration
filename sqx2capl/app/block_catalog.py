"""
block_catalog.py - THE MAPPING TABLE: dSPACE block type -> CAPL call.

This is the file to read (and edit) if you want to know or change what a block becomes.
Each dSPACE block type has one small function below. Its first docstring line shows the
mapping. The table `CATALOG` at the bottom connects block type -> function.

To support a new block type:
  1. write a function  def my_block(b, ctx):  that returns a list of Line objects
  2. add  "MyBlockType": my_block  to CATALOG
Nothing else has to change. A block type that is not in CATALOG is never ignored: the
converter writes a failing test step "NOT CONVERTED" and lists it in the report.

Helpers you can use inside a function:
  b.params / b.param("Name")   the block parameters
  ctx.tc                       the CAPL string of the current test case, e.g. "TC_03"
  ctx.code(text, labels=[...]) make a statement; it is commented out automatically if one
                               of the labels has no source on this project
  num(text)                    "3L" / "1.0" -> "3" / "1"  (raises ConvertError if not a number)
"""

import re

from dtc_table import DtcTable
from model import Line
from parameters import Parameters


class ConvertError(Exception):
    """A block that cannot be converted automatically. The message goes into the report."""


class Ctx:
    """State shared by the block functions while one test case is converted."""

    def __init__(self, labels, report, trackers, dtcs=None, params=None):
        self.labels = labels
        self.report = report
        self.trackers = trackers      # label -> CAPL tracker variable (from F175_Capture_Initalize)
        self.dtcs = dtcs or DtcTable()          # DTC name -> 3 byte code (dtc_table.csv)
        self.params = params or Parameters()    # ECU parameter -> value in ms (parameters.csv)
        self.tc = '"TC_??"'           # set by converter for every test case
        self.uses_transition_timeout = False   # set when a DTC time measurement was generated

    def code(self, text, labels=(), note=""):
        for label in labels:
            if not self.labels.available(label):
                reason = self.labels.reason(label)
                self.report.commented(text, reason)
                return [Line(text, "commented", reason)]
        self.report.converted()
        return [Line(text, "code", note)]

    def fail(self, message):
        """A failing step that stands in for something we could not convert."""
        self.report.manual(message)
        return [Line(f'testStepFail({self.tc}, "NOT CONVERTED: {_esc(message)}");', "code")]


def _esc(text):
    return text.replace("\\", "\\\\").replace('"', "'")


def num(text):
    """AutomationDesk number text -> CAPL number text. '3L' -> '3', '1.0' -> '1', '2.5' -> '2.5'."""
    t = str(text).strip().rstrip("lL")
    if t in ("True", "False"):
        return "1" if t == "True" else "0"
    try:
        f = float(t)
    except ValueError:
        raise ConvertError(f"value '{text}' is not a number")
    return str(int(f)) if f == int(f) else repr(f)


def as_int(text):
    return int(float(str(text).strip().rstrip("lL")))


# --------------------------------------------------------------------------------------
# Stimulus and wait blocks
# --------------------------------------------------------------------------------------

def write_variable(b, ctx):
    """RT_WriteVariable  ->  Sig_Write(tc, "label", value);"""
    label = b.param("VariableName")
    return ctx.code(f'Sig_Write({ctx.tc}, "{label}", {num(b.param("Value"))});', [label])


def wait(b, ctx):
    """Wait (seconds)  ->  Tc_Wait(tc, seconds);"""
    return ctx.code(f"Tc_Wait({ctx.tc}, {num(b.param('Time'))});")


def wait_param(b, ctx):
    """Wait_Param (time in an ECU parameter, unit ms)  ->  Tc_WaitParam(tc, "param", 1); or Tc_WaitMs(tc, ms);"""
    label = b.param("Parameter")
    if ctx.labels.available(label):
        return ctx.code(f'Tc_WaitParam({ctx.tc}, "{label}", 1);', note="ECU parameter, unit ms")
    fixed = ctx.params.value_ms(label)
    if fixed is not None:
        return ctx.code(f"Tc_WaitMs({ctx.tc}, {num(fixed)});", note=f"{label} from parameters.csv")
    ctx.report.note(f"Wait_Param '{label}': no source (not in the A2L) and no value in parameters.csv - "
                    f"the test FAILS at this step until the value (ms) is entered")
    return ctx.code(f'Tc_WaitParam({ctx.tc}, "{label}", 1);',
                    note="no source and no value in parameters.csv (fails on purpose)")


def proxy_write(b, ctx):
    """Proxy_write (dSPACE proxy parameter)  ->  Prx_Write(tc, "param", value);"""
    label = b.param("Parameter")
    return ctx.code(f'Prx_Write({ctx.tc}, "{label}", {num(b.param("Value"))});', [label])


def key_state(b, ctx):
    """sys_F040_KeySts (e.g. 'STOP(1)')  ->  Hil_SetKeyState(tc, 1);"""
    text = b.param("KeySts")
    m = re.search(r"\((\d+)\)", text)
    if not m:
        raise ConvertError(f"KeySts '{text}' has no numeric value in brackets")
    return ctx.code(f"Hil_SetKeyState({ctx.tc}, {m.group(1)});", note=text)


def nm_state(b, ctx):
    """BCM_NM_State_Change  ->  Nm_SetState(tc, NM_STATE_SLEEP / NM_STATE_WAKEUP);"""
    states = {"Sleep": "NM_STATE_SLEEP", "WakeUp": "NM_STATE_WAKEUP"}
    value = b.param("NM_State")
    if value not in states:
        raise ConvertError(f"NM_State '{value}' unknown")
    return ctx.code(f"Nm_SetState({ctx.tc}, {states[value]});")


def online_offline(b, ctx):
    """Switching_Online_Offline  ->  Online_Switch(tc, ONLINE_PLATFORM_ONLY / ONLINE_PLATFORM_XCP_DIAG);"""
    action = b.param("Action")
    mode = "ONLINE_PLATFORM_XCP_DIAG" if "XCP" in action else "ONLINE_PLATFORM_ONLY"
    return ctx.code(f"Online_Switch({ctx.tc}, {mode});", note=action)


# --------------------------------------------------------------------------------------
# Diagnostics
# --------------------------------------------------------------------------------------

DTC_STATE = {"Not_Active": "DTC_NOT_ACTIVE", "Active": "DTC_ACTIVE", "Passive": "DTC_PASSIVE"}


def clear_dtcs(b, ctx):
    """Diag_ClearAllDTCs  ->  Diag_ClearAllDtcs(tc);"""
    return ctx.code(f"Diag_ClearAllDtcs({ctx.tc});")


def _dtc(ctx, name):
    """DTC name of the sequence -> CAPL string (dSPACE 3 byte code if known) and the note for the line."""
    code, note = ctx.dtcs.lookup(name)
    if note.startswith("not in"):
        ctx.report.note(f"DTC {name} is not in dtc_table.csv: the SAE name is passed on to the library")
    return code, note


def check_dtc_status(b, ctx):
    """Check_DTC_Status (Active / Passive / Not_Active)  ->  Diag_CheckDtcStatus(tc, "0xCODE", DTC_xxx);"""
    status = b.param("Status")
    if status not in DTC_STATE:
        raise ConvertError(f"DTC status '{status}' unknown")
    code, note = _dtc(ctx, b.param("DTC_ID"))
    return ctx.code(f'Diag_CheckDtcStatus({ctx.tc}, "{code}", {DTC_STATE[status]});', note=note)


def dtc_active(b, ctx):
    """DTC_Active  ->  Diag_CheckDtcStatus(tc, "0xCODE", DTC_ACTIVE);"""
    code, note = _dtc(ctx, b.param("DTC_id"))
    return ctx.code(f'Diag_CheckDtcStatus({ctx.tc}, "{code}", DTC_ACTIVE);', note=note)


def dtc_passive(b, ctx):
    """DTC_Passive  ->  Diag_CheckDtcStatus(tc, "0xCODE", DTC_PASSIVE);"""
    code, note = _dtc(ctx, b.param("DTC_id"))
    return ctx.code(f'Diag_CheckDtcStatus({ctx.tc}, "{code}", DTC_PASSIVE);', note=note)


def dtc_time(b, ctx):
    """DTC_Mat_And_DeMat_Time_Measurement  ->  Diag_MarkTrigger(); Diag_CheckTransitionTime(...);"""
    kind = b.param("Mat_Or_DeMat_Time")
    if kind not in ("Maturation_Time", "DeMaturation_Time"):
        raise ConvertError(f"Mat_Or_DeMat_Time '{kind}' unknown")
    if b.param("Operator") != "Equal":
        raise ConvertError(f"Operator '{b.param('Operator')}' not supported (only Equal)")
    maturation = 1 if kind == "Maturation_Time" else 0
    ctx.report.note("DTC time measurement starts at the block (Diag_MarkTrigger directly before it), "
                    "as the preceding stimulus is the trigger")
    mark = ctx.code("Diag_MarkTrigger();")
    code, _ = _dtc(ctx, b.param("DTC_id"))
    check = ctx.code(f'Diag_CheckTransitionTime({ctx.tc}, "{code}", {maturation}, '
                     f'{num(b.param("Time_Value"))}, {num(b.param("Tolerance"))}, TRANSITION_TIMEOUT_MS);',
                     note=f"{kind} of {b.param('DTC_id')}")
    ctx.uses_transition_timeout = True
    return mark + check


# --------------------------------------------------------------------------------------
# Expected-result blocks (evaluated on the captured signals)
# Intervall_Start / Intervall_Stop are passed as milliseconds from the start of the capture.
# --------------------------------------------------------------------------------------

def _tracker(ctx, label):
    var = ctx.trackers.get(label)
    if var is None:
        raise ConvertError(f"'{label}' is checked but not in VariablesToCapture")
    return var


def _window(b):
    return num(b.param("Intervall_Start", "Interval_Start", default="0")), \
           num(b.param("Intervall_Stop", "Interval_Stop", default="0"))


def signal_constant(b, ctx):
    """Signal_is_Constant / XCP_Signal_is_Constant  ->  Cap_CheckConstant(tc, trk, value, tol, start, stop);"""
    label = b.param("Signal")
    start, stop = _window(b)
    tol = num(b.param("Tolerance", default="0"))
    return ctx.code(f"Cap_CheckConstant({ctx.tc}, {_tracker(ctx, label)}, {num(b.param('Value'))}, "
                    f"{tol}, {start}, {stop});", [label])


def edge_counts(b, ctx):
    """Raising_n_Falling_EdgeCounts_and_Max_Min_Values  ->  Cap_CheckEdges(tc, trk, nRise, nFall, min, max, start, stop);"""
    label = b.param("Signal")
    start, stop = _window(b)
    tolerances = [b.param(k, default="0") for k in
                  ("nSteigendeFlankenToleranz", "nFallendeFlankenToleranz", "Tolerance_Max", "Tolerance_Min")]
    note = ""
    if any(float(t) != 0 for t in tolerances):
        note = f"source tolerances {tolerances} NOT applied (library compares exactly)"
        ctx.report.note(note)
    return ctx.code(f"Cap_CheckEdges({ctx.tc}, {_tracker(ctx, label)}, {as_int(b.param('nSteigendeFlanken'))}, "
                    f"{as_int(b.param('nFallendeFlanken'))}, {num(b.param('Min_Value'))}, "
                    f"{num(b.param('Max_Value'))}, {start}, {stop});", [label], note)


def xcp_edge_counts(b, ctx):
    """XCP_Raising_n_Falling_Edge  ->  Cap_CheckEdges(tc, trk, nRise, nFall, min, max, start, stop);"""
    label = b.param("Signal")
    start, stop = _window(b)
    return ctx.code(f"Cap_CheckEdges({ctx.tc}, {_tracker(ctx, label)}, {as_int(b.param('n_Rising_edge'))}, "
                    f"{as_int(b.param('n_Falling_edge'))}, {num(b.param('Min_Value'))}, "
                    f"{num(b.param('Max_Value'))}, {start}, {stop});", [label])


def time_difference(b, ctx):
    """Time_Difference_Between_Edges  ->  Cap_CheckTimeDiff(tc, trkA, EDGE_x, trkB, EDGE_y, seconds, tol);"""
    edges = []
    for key in ("Signal_1_Flanke", "Signal_2_Flanke"):
        m = re.fullmatch(r"(\d+)(pos|neg)", b.param(key))
        if not m or m.group(1) != "1":
            raise ConvertError(f"{key} '{b.param(key)}' not supported (only the 1st edge: 1pos / 1neg)")
        edges.append("EDGE_RISING" if m.group(2) == "pos" else "EDGE_FALLING")
    a, c = b.param("Signal_1"), b.param("Signal_2")
    return ctx.code(f"Cap_CheckTimeDiff({ctx.tc}, {_tracker(ctx, a)}, {edges[0]}, {_tracker(ctx, c)}, {edges[1]}, "
                    f"{num(b.param('Delta_Zeit_Soll'))}, {num(b.param('Toleranz'))});", [a, c])


# --------------------------------------------------------------------------------------
# THE TABLE: dSPACE block type -> function above
# --------------------------------------------------------------------------------------

CATALOG = {
    # stimulus / wait
    "RT_WriteVariable":                                   write_variable,
    "Wait":                                               wait,
    "Wait_Param":                                         wait_param,
    "Proxy_write":                                        proxy_write,
    "sys_F040_KeySts":                                    key_state,
    "BCM_NM_State_Change":                                nm_state,
    "Switching_Online_Offline":                           online_offline,
    # diagnostics
    "Diag_ClearAllDTCs":                                  clear_dtcs,
    "Check_DTC_Status":                                   check_dtc_status,
    "DTC_Active":                                         dtc_active,
    "DTC_Passive":                                        dtc_passive,
    "DTC_Mat_And_DeMat_Time_Measurement":                 dtc_time,
    # expected results on captured signals
    "Signal_is_Constant":                                 signal_constant,
    "XCP_Signal_is_Constant":                             signal_constant,
    "Raising_n_Falling_EdgeCounts_and_Max_Min_Values":    edge_counts,
    "XCP_Raising_n_Falling_Edge":                         xcp_edge_counts,
    "Time_Difference_Between_Edges":                      time_difference,
}
# Not in the table on purpose (handled by converter.py): F175_Capture_Initalize and
# F175_Capturing_Stimulation_And_Classification (they build the capture structure).
# Flow control (For / IfThenElse / Exec / Read) is not converted block by block: see README.


# --------------------------------------------------------------------------------------
# Containers with flow control that were ported BY HAND into the CAPL library
# --------------------------------------------------------------------------------------
# A container is replaced only if its fingerprint matches. A container with the same name but
# other numbers is NOT replaced: it stays a failing "port by hand" test case.

def _walk(b):
    yield b
    for c in b.children:
        yield from _walk(c)


def bcm_sleep_container(b, ctx):
    """'BCM Sleep' container (key STOP, NM Sleep, SystemCommand polling, buses off, glovebox check)
    ->  Nm_GoToSleep(tc);   (ported by hand, see Test_Common.cin)"""
    blocks = list(_walk(b))
    has_sleep = any(x.kind == "BCM_NM_State_Change" and x.param("NM_State") == "Sleep" for x in blocks)
    has_check = any(x.name == "check SystemCmd" for x in blocks)
    try:
        waits = sorted(float(x.param("Time")) for x in blocks if x.kind == "Wait" and x.enabled)
    except ValueError:
        return None
    # the times that are fixed inside Nm_GoToSleep: 120 s, 60 s, 300 s
    if not (has_sleep and has_check and waits == [60.0, 120.0, 300.0]):
        return None
    return ctx.code(f"Nm_GoToSleep({ctx.tc});", note="BCM Sleep container, ported by hand")


KNOWN_CONTAINERS = [bcm_sleep_container]
