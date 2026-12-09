# BCM_BEG_F175_Capturing_TestBlock

Source: `94608D90-2B02-48A8-AEA5-8371E508B287.tbx`

- `MetaTemplate.Frame` **BCM_BEG_F175_Capturing_TestBlock**
  - attr: State=MetaTemplate
  - param `Attributes` (in=True out=True) = `{}`
  - `MetaTemplate.Frame` **TestBlock** -> `Test Builder.TestBlock`
    - attr: State=PrototypeInstance
    - param `Attributes` (in=True out=False) = `{}`
    - `MetaTemplate.ActualDataobjectSlot` **Data**
      - `MetaTemplate.ActualBlockSlot` **Initialization**
        - `MainLibrary.Serial` **SW_Version**
          - `MainLibrary.Serial` **Serial**
            - param `SW_Version` (in=True out=True) = `FER_C0.7.0`
            - param `List` (in=True out=True) = `[]`
            - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
              - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
              - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
              - param `PDU` (in=1 out=0) = `[u'0x22', u'0xF1', u'0x81']`
            - `MainLibrary.Exec` **Exec**
              - python:
                ```python
                x = self.ResultData
                y = x['Responses']
                y = y[0]
                Result_Data = y['RESPONSE_PDU'] 
                
                Result_Data_Hex = []
                
                #print Result_Data
                
                for x in Result_Data:
                    Result_Data_Hex.append(hex(x))
                    
                #print Result_Data_Hex
                
                Data = Result_Data_Hex[5:15]
                
                #print Data
                
                String_Data = ""
                
                for x in Data:
                    String_Data = String_Data + (x[2:])
                    
                #print String_Data
                
                self.SW_Version = String_Data.decode("hex")
                
                self.List = [self.SW_Version]
                
                print self.SW_Version
                ```
            - `Standard.LibraryLinkBlock` **DirectExecuteHexService1** -> `ControlDesk Access.DirectExecuteHexService`
              - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
              - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
              - param `PDU` (in=1 out=0) = `[u'0x22', u'0xF1', u'0x95']`
            - `MainLibrary.Exec` **Exec1**
              - python:
                ```python
                x = self.ResultData
                y = x['Responses']
                y = y[0]
                Result_Data = y['RESPONSE_PDU'] 
                
                Result_Data_Hex = []
                
                #print Result_Data
                
                for x in Result_Data:
                    Result_Data_Hex.append(hex(x))
                    
                #print Result_Data_Hex
                
                Data = Result_Data_Hex[3:5]
                
                #print Data
                
                String_Data = ""
                
                for x in Data:
                    String_Data = String_Data + (x[2:])
                    
                print String_Data
                
                self.List[0] = self.List[0]+" V0"+String_Data
                
                print self.List
                
                ```
            - `Report.AddTable` **AddTable**
        - `MetaTemplate.Frame` **TestSequence_PreCondition** -> `Test Builder.Step`
          - attr: State=PrototypeInstance
          - param `Attributes` (in=True out=False) = `{}`
          - `MetaTemplate.ActualBlockSlot` **Body**
            - `MainLibrary.Exec` **Exec**
              - python:
                ```python
                clsResultDict={}
                ```
            - `Standard.LibraryLinkBlock` **Reset** -> `Test Builder.Reset` **[DISABLED]**
              - param `Attributes` (in=True out=False) = `{}`
            - `Standard.LibraryLinkBlock` **TestSequence_PreConditions** -> `BCM Common Library.TestSequence_PreConditions` **[DISABLED]**
              - param `Spaltenueberschriften` (in=True out=True) = `[]`
            - `Standard.LibraryLinkBlock` **StopMeasurementAndRecording** -> `ControlDesk Access.StopMeasurementAndRecording`
        - `Report.CreateSubreport` **PreCondition**
          - param `Raster_XCP` (in=True out=True) = `2ms time synchronous`
          - `MainLibrary.Exec` **InitMAPort**
            - param `MAPortConfiguration` (in=True out=False) = `{u'ApplicationPath': u'', u'PlatformIdentifier': u''}`
            - param `Vendor` (in=True out=False) = `dSPACE`
            - python:
              ```python
              _AD_.MAPort.InitMAPort(_AD_.MAPortConfiguration, _AD_.Vendor)
              ```
          - `Standard.LibraryLinkBlock` **Start_Of_PreConditions** -> `Project_Lib_BEG.Start_Of_PreConditions` **[DISABLED]**
          - `Report.AddText` **Set Coding Parameters**
          - `Standard.LibraryLinkBlock` **End_Of_PreConditions** -> `Project_Lib_BEG.End_Of_PreConditions` **[DISABLED]**
          - `Report.AddText` **Initailize RT Signals**
          - `Standard.LibraryLinkBlock` **XCP Signals** -> `ControlDesk Access.AddSignalsToMainRecorder`
            - param `RemoveExistingSignalsFromMainRecorder` (in=1 out=0) = `False`
            - param `PlatformName` (in=1 out=0) = `XCP`
            - param `Raster` (in=1 out=0) = `2ms time synchronous`
            - param `Variables` (in=1 out=0) = `[u'MCore_DeNightDaySts_for_IE']`
          - `Standard.LibraryLinkBlock` **StartMeasurementAndRecording** -> `ControlDesk Access.StartMeasurementAndRecording`
          - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `0.0`
          - `MetaTemplate.FormalBlockSlot` **PreConditions**
          - `Standard.LibraryLinkBlock` **StopMeasurementAndRecording** -> `ControlDesk Access.StopMeasurementAndRecording`
          - `MetaTemplate.FormalBlockSlot` **Capture_Settings**
          - `Standard.LibraryLinkBlock` **ClearDTCs_and_Check_for_NoErrors1** -> `Project_Lib_BEG.ClearDTCs_and_Check_for_NoErrors` **[DISABLED]**
      - `MetaTemplate.ActualBlockSlot` **StepsAndEvaluation**
        - `MetaTemplate.FormalBlockSlot` **OperationSlot**
      - `MetaTemplate.ActualBlockSlot` **Cleanup**
        - `Report.CreateSubreport` **PostConditions**
          - param `Raster_XCP` (in=True out=True) = `2ms time synchronous`
          - `Report.AddText` **Re-Set_RT_Signals**
          - `Standard.LibraryLinkBlock` **XCP Signals** -> `ControlDesk Access.AddSignalsToMainRecorder`
            - param `RemoveExistingSignalsFromMainRecorder` (in=1 out=0) = `True`
            - param `PlatformName` (in=1 out=0) = `XCP`
            - param `Raster` (in=1 out=0) = `2ms time synchronous`
            - param `Variables` (in=1 out=0) = `[u'MCore_DeNightDaySts_for_IE']`
          - `Standard.LibraryLinkBlock` **StartMeasurementAndRecording** -> `ControlDesk Access.StartMeasurementAndRecording`
          - `MetaTemplate.FormalBlockSlot` **PostConditions**
          - `Standard.LibraryLinkBlock` **StopMeasurementAndRecording** -> `ControlDesk Access.StopMeasurementAndRecording`
          - `Report.AddText` **Re-Set Diag Parameters**
          - `Standard.LibraryLinkBlock` **ClearDTCs_and_Check_for_NoErrors1** -> `Project_Lib_BEG.ClearDTCs_and_Check_for_NoErrors` **[DISABLED]**
          - `Standard.LibraryLinkBlock` **Capture_Release** -> `BCM Common Library.Capture_Release`
          - `Standard.LibraryLinkBlock` **ReleaseMAPort** -> `XIL API Convenience.ReleaseMAPort`
        - `MetaTemplate.Frame` **TestSequence_PostCondition** -> `Test Builder.Step`
          - attr: State=PrototypeInstance
          - param `Attributes` (in=True out=False) = `{}`
          - `MetaTemplate.ActualBlockSlot` **Body**
            - `Standard.LibraryLinkBlock` **TestSequence_PostConditions** -> `BCM Common Library.TestSequence_PostConditions` **[DISABLED]**
              - param `Spaltenueberschriften` (in=True out=True) = `[]`
