# vTESTstudio patterns (secondary track)

CANoe is the primary target (CAPL test modules in `capl_library/`). This folder
holds only the **mapping** from library functions to vTESTstudio test patterns.
No `.vtt` / pattern project is included: those are binary vTESTstudio files and
must be created in vTESTstudio itself.

## Approach

1. Keep all logic in `capl_library/F175_Lib.cin`.
2. In vTESTstudio create one *CAPL test pattern* per row below. The pattern's
   generated CAPL calls the library function; the pattern parameters become the
   function arguments.
3. Import the generated test unit into CANoe next to the library include path.

## Pattern -> library function

| Pattern (name proposal) | Parameters | CAPL call | Replaces AutomationDesk block |
|---|---|---|---|
| F175_WriteVar | name, value | `F175_WriteVar` | RT_WriteVariable |
| F175_Wait | ms | `F175_Wait` | Wait / Wait_Param |
| F175_Impulse | name, min, max, timeS | `F175_Impulse` | Impulse_Signal |
| F175_CaptureStart / Stop | period | `F175_CaptureStart` / `F175_CaptureStop` | BCM_BEG_F175_Capturing_TestBlock |
| F175_CheckConstant | tracker, expected, tol | `F175_CheckConstant` | Signal_is_Constant |
| F175_CheckEdges | tracker, counts, min/max | `F175_CheckEdges` | Raising_n_Falling_EdgeCounts... |
| F175_CheckImpulse | tracker, value, duration | `F175_CheckImpulse` | Impulse_Value_and_Duration_Measurement |
| F175_CheckBlinking | tracker, low/high time, tol | `F175_CheckBlinking` | Blinking_Duration_n_Amplitudes |
| F175_CheckEdgeDelta | trackers, edges, delta | `F175_CheckEdgeDelta` | Time_Difference_Between_Edges |
| F175_CyclicMessageTest | id, chan, cycle, tol, dlc | `F175_CyclicMessageTest` | Cyclic_Message_Test |
| F175_MsgPresence | id, chan, present | `F175_MsgPresence` | Msg_Evaluation |
| F175_DiagSession | session | `F175_DiagSession` | Session_Control |
| F175_DiagSecurityAccess | level | `F175_DiagSecurityAccess` | Security_Access / _02 |
| F175_ClearAndCheckNoDtc | - | `F175_ClearAndCheckNoDtc` | ClearDTCs_and_Check_for_NoErrors |
| F175_CheckDtcStatus | dtc, state | `F175_CheckDtcStatus` | Check_DTC_Status / DTC_Active / DTC_Passive |
| F175_DtcMeasureTime | dtc, state, time, tol | `F175_DtcMeasureTime` | Diag_DTC_(De_)Qualification_Time |

Not migrated to patterns: `XML_generator_F167/F175` and plot/report blocks (replaced
by the native CANoe test report), FIU blocks (need VT System fault insertion).
