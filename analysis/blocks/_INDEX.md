# AutomationDesk block inventory

| Block file | Block name | Nodes | Exec code lines | dSPACE/ext links | Python imports |
|---|---|---|---|---|---|
| No_DTC_Present__0000EFE8.md | No_DTC_Present | 13 | 163 | ControlDesk Access.DirectExecuteHexService x1, Test Builder.AddVerdict x1 |  |
| ClearDTCs_and_Check_for_NoErrors__00AB2084.md | ClearDTCs_and_Check_for_NoErrors | 4 | 0 | BCM Common Library.Diag_ClearAllDTCs x1, BCM Common Library.Diag_ReadDTCs x1 |  |
| Param_write__00EEB342.md | Param_write | 29 | 268 | Project_Library_F175.Session_Control x2, ControlDesk Access.DirectExecuteHexService x2, Test Builder.AddVerdict x2, Project_Library_F175.sys_F040_KeySts x2, XIL API Convenience.Read x1 |  |
| Wait_Param__048489AB.md | Wait_Param | 5 | 6 | BCM Common Library.Wait x1 |  |
| sys_F040_KeySts__089DBDBB.md | sys_F040_KeySts | 48 | 52 | BCM Common Library.RT_WriteVariables x7, BCM Common Library.RT_WriteVariable x3, BCM Common Library.Wait x3, XIL API Convenience.Read x2, Project_Library_F175.Proxy_write x1, Test Builder.AddVerdict x1 |  |
| End_Of_PreConditions__10C787FB.md | End_Of_PreConditions | 2 | 0 |  |  |
| DTC_Mat_And_DeMat_Time_Measurement__1300CA65.md | DTC_Mat_And_DeMat_Time_Measurement | 36 | 288 | ControlDesk Access.DirectExecuteHexService x2, Test Builder.AddVerdict x2 | pythoncom, time |
| XCP_Param_Impulse_Value_and_Duration_Measurement__16EB924F.md | XCP_Param_Impulse_Value_and_Duration_Measurement | 79 | 155 | BCM Common Library.Function_set_clsResult x5, BCM Common Library.Function_clsResult_into_Dict x5, Test Builder.AddVerdict x3, BCM Common Library.XCP_Funktion_calcSignalintervall x1, BCM Common Library.Add_Graph_to_Report x1, BCM Common Library.Function_calcSignalart x1 |  |
| Create_FIU__1CCCDAFA.md | Create_FIU | 6 | 18 | BCM Common Library.EESPort_Init x1, BCM Common Library.EESPort_ActivateError x1 |  |
| Impulse_Signal__1EC25864.md | Impulse_Signal | 6 | 0 | BCM Common Library.RT_WriteVariable x3, BCM Common Library.Wait x1 |  |
| Identification_Values__27F112F4.md | Identification_Values | 10 | 59 | ControlDesk Access.DirectExecuteHexService x1, Test Builder.AddVerdict x1 |  |
| sys_F040_KeySts1__4180DB71.md | sys_F040_KeySts1 | 45 | 58 | BCM Common Library.RT_WriteVariables x7, BCM Common Library.RT_WriteVariable x3, BCM Common Library.Wait x3, XIL API Convenience.Read x2, Project_Library_F175.Proxy_write x1, Test Builder.AddVerdict x1 |  |
| Msg_Evaluation_LIN__41BDF1AA.md | Msg_Evaluation_LIN | 31 | 108 | Test Builder.AddVerdict x4 | matplotlib.pyplot, numpy, os |
| F175_Capturing_Stimulation_And_Classification__47C9B530.md | F175_Capturing_Stimulation_And_Classification | 50 | 168 | BCM Common Library.Wait x2, XIL API Convenience.StartCapture x1, ControlDesk Access.StartMeasurementAndRecording x1, XIL API Convenience.StopCapture x1, ControlDesk Access.StopMeasurementAndRecording x1, XIL API Convenience.GetCaptureResult x1 | os |
| DTC_Passive__4CA0223A.md | DTC_Passive | 52 | 606 | ControlDesk Access.DirectExecuteHexService x4, Test Builder.AddVerdict x3 | asamd3, datetime, time |
| DTC_Active__50684FA5.md | DTC_Active | 33 | 372 | Test Builder.AddVerdict x2, ControlDesk Access.DirectExecuteHexService x1, Project_Library_F175.Check_DTC_Status x1 | asamd3, time |
| Param_read__5296D7F1.md | Param_read | 16 | 73 | BCM Common Library.Wait x2, ControlDesk Access.DirectExecuteHexService x2, Test Builder.AddVerdict x1 |  |
| XCP_String__5389D3C8.md | XCP_String | 13 | 82 |  | os |
| sys_F858_NBC_Night_DaySts_for_IE_to_Day__5A2CC707.md | sys_F858_NBC_Night_DaySts_for_IE to Day | 107 | 201 | BCM Common Library.RT_WriteVariable x30, ControlDesk Access.DirectExecuteHexService x8, Project_Library_F175.Proxy_write x3, BCM Common Library.Wait x3, ControlDesk Access.ReadVariableValue x3, Test Builder.AddVerdict x3 |  |
| F175_Capture_Initalize__6991ABE5.md | F175_Capture_Initalize | 18 | 57 | XIL API Convenience.InitializeCapture x1, XIL API Convenience.ConfigureStartCondition x1, ControlDesk Access.AddSignalsToMainRecorder x1 | re |
| Param_Impulse_Value_and_Duration_Measurement__6A871F39.md | Param_Impulse_Value_and_Duration_Measurement | 5 | 7 | BCM Common Library.Impulse_Value_and_Duration_Measurement x1 |  |
| DeInit_Sequence__72D5EACE.md | DeInit_Sequence | 15 | 18 | Test Builder.Step x1, Project_Lib_BEG.Sti_KL30_Reset x1, XIL API Convenience.InitMAPort x1, XIL API Convenience.ReleaseMAPort x1, BCM Common Library.EESPort_Release x1 |  |
| Blinking_Evaluation__72FE2E02.md | Blinking_Evaluation | 5 | 5 | BCM Common Library.Blinking_Duration_n_Amplitudes x1 |  |
| Cyclic_Message_Test__73489A64.md | Cyclic_Message_Test | 14 | 76 | XIL API Convenience.Read x3, Test Builder.AddVerdict x1 |  |
| XML_generator_F175__74585093.md | XML_generator_F175 | 3 | 67 |  | os, xml.dom.minidom, xml.etree.cElementTree |
| Immo_Signal_is_Constant__7EACEC93.md | Immo_Signal_is_Constant | 19 | 190 | XIL API Convenience.Read x1, Test Builder.AddVerdict x1, XIL API Convenience.Write x1, BCM Common Library.RT_ReadVariable x1 |  |
| XCP_Signal_is_Constant__8E343874.md | XCP_Signal_is_Constant | 29 | 45 | Test Builder.AddVerdict x2, BCM Common Library.XCP_Funktion_calcSignalintervall x1, BCM Common Library.Add_Graph_to_Report x1, BCM Common Library.Function_set_clsResult x1, BCM Common Library.Function_clsResult_into_Dict x1 |  |
| Proxy_read__902915C8.md | Proxy_read | 19 | 128 | ControlDesk Access.DirectExecuteHexService x3, Test Builder.AddVerdict x1 |  |
| BCM_BEG_F175_Capturing_TestBlock__94608D90.md | BCM_BEG_F175_Capturing_TestBlock | 46 | 61 | ControlDesk Access.StopMeasurementAndRecording x3, ControlDesk Access.DirectExecuteHexService x2, Test Builder.Step x2, ControlDesk Access.AddSignalsToMainRecorder x2, ControlDesk Access.StartMeasurementAndRecording x2, Project_Lib_BEG.ClearDTCs_and_Check_for_NoErrors x2 |  |
| XCP_Blinking_Duration_n_Amplitudes__9973E9E0.md | XCP_Blinking_Duration_n_Amplitudes | 50 | 313 | BCM Common Library.Function_set_clsResult x3, BCM Common Library.Function_clsResult_into_Dict x3, Test Builder.AddVerdict x3, Project Library.XCP_Funktion_calcSignalintervall x1, BCM Common Library.Function_calcSignalart x1, BCM Common Library.Function_calcSignalBinarisieren x1 |  |
| BUS_Navigator_Logging_STOP__9CAC5CD6.md | BUS_Navigator_Logging STOP | 3 | 29 |  | dspace.com, win32com.client |
| Tester_Present__9D62EFB4.md | Tester_Present | 12 | 0 | XIL API Convenience.Write x7, Test Builder.AddVerdict x2 |  |
| XCP_Time_Difference_Between_Edges__9EB0312C.md | XCP_Time_Difference_Between_Edges | 1 | 0 |  |  |
| Session_Control__A9406B2A.md | Session_Control | 15 | 56 | ControlDesk Access.DirectExecuteHexService x2, Test Builder.AddVerdict x1 |  |
| Security_Access_02__A9A3DA67.md | Security_Access_02 | 16 | 41 | ControlDesk Access.DirectExecuteHexService x3, BCM Common Library.Wait x1, Test Builder.AddVerdict x1 |  |
| Msg_Evaluation__A9B8A0A6.md | Msg_Evaluation | 31 | 102 | Test Builder.AddVerdict x4 | matplotlib.pyplot, numpy, os |
| Trunk_State__B653D55B.md | Trunk_State | 257 | 121 | XIL API Convenience.Write x125, BCM Common Library.Wait x20, XIL API Convenience.Read x10, ControlDesk Access.DirectExecuteHexService x2, Project_Library_F175.Proxy_write x1, Test Builder.AddVerdict x1 |  |
| Start_Of_PreConditions__B8306CB5.md | Start_Of_PreConditions | 3 | 0 | BCM Common Library.RT_WriteVariables x1 |  |
| TI_Preconditions_Check__B8F9EE5D.md | TI_Preconditions_Check | 42 | 48 | XIL API Convenience.Write x18, XIL API Convenience.Read x4, Test Builder.AddVerdict x1 |  |
| XML_generator_F167__BB2FD915.md | XML_generator_F167 | 3 | 67 |  | os, xml.dom.minidom, xml.etree.cElementTree |
| F175_BCM_BEG_SBT_TestBlock__BC2AB283.md | F175_BCM_BEG_SBT_TestBlock | 67 | 180 | ControlDesk Access.StopMeasurementAndRecording x3, ControlDesk Access.StartMeasurementAndRecording x2, Signal-Based Testing.TestBlock x1, XIL API Convenience.InitMAPort x1, ControlDesk Access.DirectExecuteHexService x1, ControlDesk Access.AddSignalsToMainRecorder x1 | os |
| Init_Sequence__C01D4E2A.md | Init_Sequence | 401 | 312 | XIL API Convenience.Write x104, BCM Common Library.Wait x32, XIL API Convenience.Read x8, ControlDesk Access.DirectExecuteHexService x4, Test Builder.Reset x4, Test Builder.Step x4 | platform, time |
| Time_Difference_Between_Edges__C33E17DE.md | Time_Difference_Between_Edges | 41 | 135 | BCM Common Library.Function_MesswerteReduzieren x2, BCM Common Library.Function_calcFlankenVorhanden x2, BCM Common Library.Function_calcAnzahlPositionFlanken x2, Test Builder.AddVerdict x2, BCM Common Library.Function_set_clsResult x1, BCM Common Library.Function_clsResult_into_Dict x1 |  |
| Diag_DTC_Qualification_Time__CEE561A7.md | Diag_DTC_Qualification_Time | 17 | 410 | ControlDesk Access.DirectExecuteHexService x1, Test Builder.AddVerdict x1 | asamd3, time |
| BCM_NM_State_Change__D7759734.md | BCM_NM_State_Change | 164 | 140 | XIL API Convenience.Write x63, XIL API Convenience.Read x9, BCM Common Library.Wait x6, Test Builder.AddVerdict x3, ControlDesk Access.DirectExecuteHexService x2 |  |
| Remove_FIU__DC04F81A.md | Remove_FIU | 4 | 0 | BCM Common Library.EESPort_DeActivateErrors x1, BCM Common Library.EESPort_Release x1 |  |
| BUS_Navigator_Logging_START__DE4FC70A.md | BUS_Navigator_Logging START | 3 | 75 |  | dspace.com, win32com.client |
| Create_Multiple_Faults__E26D63D2.md | Create_Multiple_Faults | 9 | 22 | BCM Common Library.EESPort_Init x1, BCM Common Library.EESPort_ActivateError x1, BCM Common Library.EESPort_Activate_MultiPinError x1 |  |
| IO_Control__E4C34891.md | IO_Control | 11 | 70 | ControlDesk Access.DirectExecuteHexService x1, Test Builder.AddVerdict x1 |  |
| Measure_Value__E58D6D84.md | Measure_Value | 11 | 141 | ControlDesk Access.DirectExecuteHexService x1, Test Builder.AddVerdict x1 |  |
| Check_DTC_Status__E5A048CD.md | Check_DTC_Status | 20 | 234 | ControlDesk Access.DirectExecuteHexService x3, Test Builder.AddVerdict x1 | datetime, time |
| XCP_Impulse_Value_and_Duration_Measurement__EAAB9DC7.md | XCP_Impulse_Value_and_Duration_Measurement | 75 | 148 | BCM Common Library.Function_set_clsResult x5, BCM Common Library.Function_clsResult_into_Dict x5, Test Builder.AddVerdict x3, BCM Common Library.XCP_Funktion_calcSignalintervall x1, BCM Common Library.Add_Graph_to_Report x1, BCM Common Library.Function_calcSignalart x1 |  |
| Diag_DTC_De_Qualification_Time__EE1D0632.md | Diag_DTC_De_Qualification_Time | 17 | 419 | ControlDesk Access.DirectExecuteHexService x1, Test Builder.AddVerdict x1 | asamd3, time |
| Proxy_write__F0A9EFF5.md | Proxy_write | 93 | 901 | ControlDesk Access.DirectExecuteHexService x18, Test Builder.AddVerdict x6, BCM Common Library.Wait x6, Project_Library_F175.sys_F040_KeySts x2, XIL API Convenience.Read x1 |  |
| Security_Access__F2E87BB6.md | Security_Access | 58 | 375 | ControlDesk Access.DirectExecuteHexService x9, BCM Common Library.Wait x3, Test Builder.AddVerdict x3 |  |
| XCP_Raising_n_Falling_Edge__F4AFDC84.md | XCP_Raising_n_Falling_Edge | 46 | 180 | BCM Common Library.Function_clsResult_into_Dict x2, Test Builder.AddVerdict x2, BCM Common Library.XCP_Funktion_calcSignalintervall x1, BCM Common Library.Function_calcSignalart x1, BCM Common Library.Function_calcSignalBinarisieren x1, BCM Common Library.Function_calcFlankenVorhanden x1 |  |
| Power_Mode_Status__FAEB23F2.md | Power_Mode_Status | 45 | 122 | ControlDesk Access.DirectExecuteHexService x4, XIL API Convenience.Read x4, BCM Common Library.RT_WriteVariable x2, Test Builder.AddVerdict x2, Project_Library_F175.Proxy_write x1, Project_Library_F175.Session_Control x1 |  |
| Init_Sequence__Init_Seq.md | Init_Sequence | 828 | 600 | XIL API Convenience.Write x197, BCM Common Library.Wait x54, XIL API Convenience.Read x18, Test Builder.Reset x9, Test Builder.Step x9, XIL API Convenience.InitMAPort x9 | platform, time |

## Link totals
- XIL API Convenience.Write: 515
- BCM Common Library.Wait: 139
- ControlDesk Access.DirectExecuteHexService: 84
- Test Builder.AddVerdict: 68
- XIL API Convenience.Read: 63
- BCM Common Library.RT_WriteVariable: 41
- Project_Library_F175.Proxy_write: 20
- BCM Common Library.Function_clsResult_into_Dict: 17
- BCM Common Library.Function_set_clsResult: 16
- Test Builder.Step: 16
- BCM Common Library.RT_WriteVariables: 15
- XIL API Convenience.InitMAPort: 15
- Project_Lib_BEG.Sti_KL30_Reset: 14
- Test Builder.Reset: 14
- ControlDesk Access.StopOnlineCalibration: 13
- ControlDesk Access.StartOnlineCalibration: 13
- ControlDesk Access.StopMeasurementAndRecording: 7
- BCM Common Library.Function_calcFlankenVorhanden: 6
- BCM Common Library.Function_calcAnzahlPositionFlanken: 6
- ControlDesk Access.StartMeasurementAndRecording: 5
- Project_Library_F175.sys_F040_KeySts: 4
- BCM Common Library.XCP_Funktion_calcSignalintervall: 4
- BCM Common Library.Add_Graph_to_Report: 4
- BCM Common Library.Function_calcSignalart: 4
- BCM Common Library.Function_calcSignalBinarisieren: 4
- ControlDesk Access.AddSignalsToMainRecorder: 4
- Project_Library_F175.Session_Control: 3
- BCM Common Library.Function_calcPeriodenlaenge: 3
- ControlDesk Access.ReadVariableValue: 3
- XIL API Convenience.ReleaseMAPort: 3
- BCM Common Library.EESPort_Init: 2
- BCM Common Library.EESPort_ActivateError: 2
- XIL API Convenience.StartCapture: 2
- XIL API Convenience.StopCapture: 2
- XIL API Convenience.GetCaptureResult: 2
- BCM Common Library.StoreCaptureResultsInDict: 2
- BCM Common Library.AddPlotsToReport: 2
- ControlDesk Access.GetRecordedData: 2
- XIL API Convenience.ConfigureStartCondition: 2
- BCM Common Library.EESPort_Release: 2
- Project_Lib_BEG.ClearDTCs_and_Check_for_NoErrors: 2
- BCM Common Library.Capture_Release: 2
- BCM Common Library.Function_MesswerteReduzieren: 2
- BCM Common Library.Diag_ClearAllDTCs: 1
- BCM Common Library.Diag_ReadDTCs: 1
- Project_Library_F175.Check_DTC_Status: 1
- XIL API Convenience.InitializeCapture: 1
- BCM Common Library.Impulse_Value_and_Duration_Measurement: 1
- BCM Common Library.Blinking_Duration_n_Amplitudes: 1
- BCM Common Library.RT_ReadVariable: 1
- Test Builder.TestBlock: 1
- BCM Common Library.TestSequence_PreConditions: 1
- Project_Lib_BEG.Start_Of_PreConditions: 1
- Project_Lib_BEG.End_Of_PreConditions: 1
- BCM Common Library.TestSequence_PostConditions: 1
- Project Library.XCP_Funktion_calcSignalintervall: 1
- Signal-Based Testing.TestBlock: 1
- BCM Common Library.EESPort_DeActivateErrors: 1
- BCM Common Library.EESPort_Activate_MultiPinError: 1
