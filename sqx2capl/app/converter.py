"""
converter.py - STEP 2: turn the block tree of one sequence into a CAPL Module (see model.py).

How a dSPACE sequence maps to a CAPL test module
------------------------------------------------
  BCM_BEG_F175_Capturing_TestBlock   (only if enabled)      -> one .can file
    PreConditions                                           -> testcase TC_00_Preconditions
    Capture_Settings / F175_Capture_Initalize               -> SetupCapture()  (called at the end of TC_00)
    OperationSlot
      F175_Capturing_Stimulation_And_Classification  (xN)   -> testcase TC_01_Step, TC_02_Step, ...
          Stimulate                                            statements between Cap_Begin and Cap_End
          ExpectedResult                                       Cap_Check... after Cap_End
      any other container (e.g. "BCM Sleep")                -> a hand-ported library call if it is in
                                                               KNOWN_CONTAINERS (block_catalog.py), else
                                                               testcase TC_nn_ManualPort (NOT converted)
    PostConditions                                          -> testcase TC_99_Postconditions

The frame F175_Capturing_Stimulation_And_Classification is a dSPACE library template (see
Project_Library_F175/.../47C9B530-...tbx). Its order is:
    StartCapture, Wait 1 s, <Stimulate>, Wait 1 s, StopCapture, <ExpectedResult>
so a capture window is 1 s before and 1 s after the stimulus. These two waits are taken from the
template (CAP_PRE_S / CAP_POST_S below).
"""

import math
import re

from block_catalog import CATALOG, KNOWN_CONTAINERS, ConvertError, Ctx
from model import Line, Module, TestCase

FRAME_KIND = "F175_Capturing_Stimulation_And_Classification"
CAPTURE_INIT_KIND = "F175_Capture_Initalize"

CAP_PRE_S = 1.0           # Wait before the stimulus, from the frame template
CAP_POST_S = 1.0          # Wait after the stimulus, from the frame template
TRANSITION_TIMEOUT_MS = 10000

# Capture buffer of Capture.cin (must match CAP_MAX_SAMPLES / LIB_SAMPLE_MS / CAP_MAX_TRACKERS in Lib_Config.cin)
MAX_SAMPLES = 3000
MIN_SAMPLE_MS = 10
MAX_TRACKERS = 16


# --------------------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------------------

def _detail(b):
    """Short text that identifies a block in comments and in the report."""
    for key in ("Signal", "VariableName", "DTC_id", "DTC_ID", "Parameter", "Time", "NM_State", "Action"):
        if b.params.get(key):
            return b.params[key]
    return ""


def _outline(b, depth=0):
    """The source tree of a block as comment lines (used where we cannot convert)."""
    lines = [Line("  " * depth + f"{b.name}  [{b.kind or b.xsi_type.split('.')[-1] or 'container'}]"
                  + ("" if b.enabled else "  (disabled)"), "comment")]
    for c in b.children:
        lines += _outline(c, depth + 1)
    return lines


def convert_block(b, ctx):
    """One enabled or disabled source block -> CAPL lines."""
    name = b.kind or b.name

    if not b.enabled:
        text = f"{name} {_detail(b)}".strip()
        ctx.report.disabled(text)
        return [Line(f"(disabled in source) {text}", "comment")]

    handler = CATALOG.get(b.kind)
    if handler is None:
        what = f"block type '{b.kind}'" if b.kind else f"container '{b.name}'"
        return ctx.fail(f"{what} has no converter ({b.name}) - port by hand") + _outline(b)

    try:
        return handler(b, ctx)
    except (ConvertError, ValueError, KeyError) as e:
        return ctx.fail(f"{b.name}: {e}") + _outline(b)


def convert_blocks(blocks, ctx):
    lines = []
    for b in blocks:
        lines += convert_block(b, ctx)
    return lines


def _sample_ms(window_s):
    """Smallest sample period (multiple of MIN_SAMPLE_MS) whose buffer covers the window."""
    needed = math.ceil(window_s * 1000 / (MAX_SAMPLES - 100))
    return max(MIN_SAMPLE_MS, int(math.ceil(needed / MIN_SAMPLE_MS) * MIN_SAMPLE_MS))


def _tracker_var(label, used):
    base = re.sub(r"^(si_sys_|so_sys_|sys_)", "", label)
    name = "gTrk_" + re.sub(r"\W", "_", base)
    if name in used:                       # same short name for two labels: use the full label
        name = "gTrk_" + re.sub(r"\W", "_", label)
    return name


# --------------------------------------------------------------------------------------
# capture settings and frames
# --------------------------------------------------------------------------------------

def _convert_capture_settings(section, module, ctx):
    """F175_Capture_Initalize(VariablesToCapture) -> Cap_Clear + one Cap_Add per label."""
    init = section.find(kind=CAPTURE_INIT_KIND) if section else None
    module.setup_lines.append(Line("Cap_Clear();"))
    if init is None:
        ctx.report.manual("no F175_Capture_Initalize found: no signals are captured")
        return
    if not init.enabled:
        ctx.report.disabled("F175_Capture_Initalize")
        return

    wanted = list(dict.fromkeys(re.findall(r"u'([^']+)'", init.params.get("VariablesToCapture", ""))))
    added = 0
    for label in wanted:
        var = _tracker_var(label, set(module.trackers.values()))
        module.trackers[label] = var
        ctx.trackers[label] = var
        ok = ctx.labels.available(label)
        module.tracker_available[label] = ok
        text = f'{var} = Cap_Add("{label}");'
        if not ok:
            reason = ctx.labels.reason(label)
            ctx.report.commented(text, reason)
            module.setup_lines.append(Line(text, "commented", reason))
            continue
        added += 1
        ctx.report.converted()
        module.setup_lines.append(Line(text))
    if added > MAX_TRACKERS:
        ctx.report.manual(f"{added} signals captured, the library holds {MAX_TRACKERS} (CAP_MAX_TRACKERS)")


def _convert_frame(frame, number, ctx, module, state):
    """One F175_Capturing_Stimulation_And_Classification frame -> one testcase."""
    ctx.tc = f'"TC_{number:02d}"'
    stim = frame.find(role="Stimulate")
    result = frame.find(role="ExpectedResult")
    stim_blocks = stim.children if stim else []

    # length of the capture window -> sample period (the buffer has a fixed number of samples)
    window_s = CAP_PRE_S + CAP_POST_S
    for b in stim_blocks:
        if b.enabled and b.kind == "Wait":
            try:
                window_s += float(b.param("Time"))
            except ValueError:
                pass
        if b.enabled and b.kind == "Wait_Param":
            fixed = ctx.params.value_ms(b.param("Parameter"))
            if fixed is not None:
                window_s += fixed / 1000.0
            else:
                ctx.report.note(f"TC_{number:02d}: Wait_Param time is unknown, the capture window may be longer "
                                f"than planned (sample period chosen without it)")
    sample_ms = _sample_ms(window_s)

    lines = [Line(f"Capture window about {window_s:.1f} s", "comment")]
    if sample_ms != state["sample_ms"]:
        lines += ctx.code(f"Cap_SetSampleMs({sample_ms});", note="window longer than 30 s at 10 ms")
        ctx.report.note(f"TC_{number:02d}: capture window {window_s:.0f} s, sample period raised to "
                        f"{sample_ms} ms (edge times are accurate to this value)")
        state["sample_ms"] = sample_ms

    lines.append(Line("--- StartCapture, then the wait of the frame template", "comment"))
    lines += ctx.code(f"Cap_Begin({ctx.tc});")
    lines += ctx.code("testWaitForTimeout(CAP_PRE_MS);")
    lines.append(Line("--- Stimulate", "comment"))
    lines += convert_blocks(stim_blocks, ctx)
    lines.append(Line("--- wait of the frame template, then StopCapture", "comment"))
    lines += ctx.code(f"Cap_End({ctx.tc}, CAP_POST_MS);")
    lines.append(Line("--- ExpectedResult", "comment"))
    lines += convert_blocks(result.children if result else [], ctx)

    return TestCase(f"TC_{number:02d}_Step", frame.name, lines)


def _convert_container(block, number, ctx):
    """A non-frame container: a hand-ported one (KNOWN_CONTAINERS) or else a failing manual testcase."""
    ctx.tc = f'"TC_{number:02d}"'
    for known in KNOWN_CONTAINERS:
        lines = known(block, ctx)
        if lines is not None:
            name = re.sub(r"\W", "", block.name) or "Block"
            return TestCase(f"TC_{number:02d}_{name}", block.name, lines)
    return _convert_manual(block, number, ctx)


def _convert_manual(block, number, ctx):
    """A container we do not convert (loops, conditions, scripts): failing step + the source tree."""
    ctx.tc = f'"TC_{number:02d}"'
    name = re.sub(r"\W", "", block.name) or "Block"
    lines = ctx.fail(f"container '{block.name}' contains flow control (For / IfThenElse / Exec / Read) - port by hand")
    lines.append(Line("Source structure:", "comment"))
    lines += _outline(block)
    return TestCase(f"TC_{number:02d}_ManualPort_{name}", block.name, lines)


# --------------------------------------------------------------------------------------
# public entry point
# --------------------------------------------------------------------------------------

def _file_stem(title):
    return re.sub(r"[^A-Za-z0-9_]+", "_", title).strip("_")


def convert_sequence(seq, labels, project, report, dtcs=None, params=None):
    """Sequence -> list of Modules (one per ENABLED test block, normally exactly one)."""
    modules = []
    enabled = [tb for tb in seq.test_blocks if tb.enabled]
    for tb in seq.test_blocks:
        if not tb.enabled:
            report.disabled(f"test block {tb.name}")

    for index, tb in enumerate(enabled, start=1):
        stem = _file_stem(seq.title) + (f"_TB{index}" if len(enabled) > 1 else "")
        module = Module(title=seq.title, source_file=seq.file_name, project=project, file_stem=stem)
        ctx = Ctx(labels, report, {}, dtcs, params)
        state = {"sample_ms": MIN_SAMPLE_MS}

        # TC_00: binding report, preconditions + capture setup
        ctx.tc = '"TC_00"'
        pre = tb.find(role="PreConditions")
        lines = ctx.code(f"Tc_BindingReport({ctx.tc});", note="which targets (SIM / REAL) the labels use")
        lines += convert_blocks(pre.children if pre else [], ctx)
        _convert_capture_settings(tb.find(role="Capture_Settings"), module, ctx)
        lines.append(Line("SetupCapture();"))
        module.test_cases.append(TestCase("TC_00_Preconditions", "Preconditions", lines))

        # TC_01..: frames in order
        number = 0
        slot = tb.find(role="OperationSlot")
        for block in (slot.children if slot else []):
            number += 1
            if not block.enabled:
                report.disabled(f"{block.kind or block.name} {block.name}")
                module.test_cases.append(TestCase(
                    f"TC_{number:02d}_Disabled", block.name,
                    [Line(f"(disabled in source) {block.name} - not converted", "comment")]))
                continue
            if block.kind == FRAME_KIND:
                module.test_cases.append(_convert_frame(block, number, ctx, module, state))
            else:
                module.test_cases.append(_convert_container(block, number, ctx))

        # TC_99: postconditions
        ctx.tc = '"TC_99"'
        post = tb.find(role="PostConditions")
        module.test_cases.append(TestCase(
            "TC_99_Postconditions", "Postconditions", convert_blocks(post.children if post else [], ctx)))

        module.constants.append(("CAP_PRE_MS", int(CAP_PRE_S * 1000), "frame template: Wait before the stimulus"))
        module.constants.append(("CAP_POST_MS", int(CAP_POST_S * 1000), "frame template: Wait after the stimulus"))
        if ctx.uses_transition_timeout:
            module.constants.append(("TRANSITION_TIMEOUT_MS", TRANSITION_TIMEOUT_MS,
                                     "max wait for a DTC state change (not in the source)"))
        modules.append(module)
    return modules
