# BCM_NM_State_Change

Source: `D7759734-D414-4937-81F3-37F1927F0360.tbx`

- `MainLibrary.Serial` **BCM_NM_State_Change**
  - condition: `self.NM_State=="Sleep"`
  - condition: `self.Hazard_Status == 1`
  - condition: `self.NM_State=="WakeUp"`
  - condition: `self.Vehicle_Variant == '167'`
  - condition: `self.NM_State=="Sleep"`
  - condition: `self.Hazard_Status == 1`
  - condition: `self.NM_State=="WakeUp"`
  - condition: `self.NM_State=="Sleep"`
  - condition: `self.Hazard_Status == 1`
  - condition: `self.NM_State=="WakeUp"`
  - param `NM_State` (in=True out=True) = `Sleep`
  - `MainLibrary.Serial` **_impl_** **[DISABLED]**
    - condition: `self.NM_State=="Sleep"`
    - condition: `self.Hazard_Status == 1`
    - condition: `self.NM_State=="WakeUp"`
    - param `Output` (in=True out=True) = `[]`
    - param `Color` (in=True out=True) = `[]`
    - `Report.CreateSubreport` **CreateSubreport**
      - condition: `self.NM_State=="Sleep"`
      - condition: `self.Hazard_Status == 1`
      - condition: `self.NM_State=="WakeUp"`
      - `MainLibrary.IfThenElse` **_Sleep_**
        - condition: `self.NM_State=="Sleep"`
        - condition: `self.Hazard_Status == 1`
        - condition: `self.NM_State=="Sleep"`
        - condition: `self.NM_State=="Sleep"`
        - condition: `self.Hazard_Status == 1`
        - `MainLibrary.Serial` **KeyOff**
          - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_C_NCM2/TX/StopStartSts`
            - param `Value` (in=True out=False) = `0`
          - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/NPS_INFO/TX/ParkingLightsCommand`
            - param `Value` (in=True out=False) = `0`
          - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/BRAKE_FE3/TX/NFR_Speed_FA`
            - param `Value` (in=True out=False) = `0`
          - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/BRAKE_FE3/TX/NFR_Speed_FA_FailSts`
            - param `Value` (in=True out=False) = `0`
          - `Standard.LibraryLinkBlock` **Write5** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Klemmensteuerung/A44_Terminal_15_switch/Control/Value`
            - param `Value` (in=True out=False) = `0`
          - `Standard.LibraryLinkBlock` **Write6** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Klemmensteuerung/A47_Terminal_15_redundant_switch/Control/Value`
            - param `Value` (in=True out=False) = `0`
          - `Standard.LibraryLinkBlock` **Write7** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Klemmensteuerung/A54_Terminal_S_switch/Control/Value`
            - param `Value` (in=True out=False) = `0`
          - `Standard.LibraryLinkBlock` **Write8** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_C_NCM2/TX/EngineSts`
            - param `Value` (in=True out=False) = `0`
        - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
          - param `Time` (in=True out=True) = `1`
        - `MainLibrary.Serial` **Hazard_Logic_Check**
          - condition: `self.Hazard_Status == 1`
          - param `Hazard_Status` (in=True out=True) = `0`
          - `Standard.LibraryLinkBlock` **Read1** -> `XIL API Convenience.Read`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/VEHSTAT/RX/HazardLightSts`
            - param `Value` (in=0 out=1) = `3L`
            - param `OfflineValue` (in=True out=False) = `None`
          - `MainLibrary.IfThenElse` **IfThenElse**
            - condition: `self.Hazard_Status == 1`
            - condition: `self.Hazard_Status == 1`
            - condition: `self.Hazard_Status == 1`
            - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
              - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Blinker_Warnblinker/C42_hazard_lights_on_request_button/Control/Value`
              - param `Value` (in=True out=False) = `0`
            - `MainLibrary.Sleep` **Sleep**
            - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
              - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Blinker_Warnblinker/C42_hazard_lights_on_request_button/Control/Value`
              - param `Value` (in=True out=False) = `1`
            - `MainLibrary.Sleep` **Sleep1**
            - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
              - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Blinker_Warnblinker/C42_hazard_lights_on_request_button/Control/Value`
              - param `Value` (in=True out=False) = `0`
            - `Operation` **Operation**
        - `MainLibrary.Serial` **NM_Messages**
          - `MainLibrary.Range` **Range**
            - param `Value` (in=True out=True) = `0.0`
            - `MainLibrary.Exec` **Exec**
              - python:
                ```python
                self.Path = self.Current[1]
                self.Value = float(self.Current[2])
                ```
            - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
              - param `Value` (in=True out=False) = `None`
          - `Standard.LibraryLinkBlock` **Wait2** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `45`
          - `Standard.LibraryLinkBlock` **Read** -> `XIL API Convenience.Read`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/NWM_NBC/RX/SystemCommand`
            - param `Value` (in=0 out=1) = `3L`
            - param `OfflineValue` (in=True out=False) = `None`
        - `Report.AddTable` **AddTable**
        - `MainLibrary.Exec` **Exec**
          - python:
            ```python
            if self.Read == 3:
                self.Output = [["Sleep","Sleep","Passed"]]
                self.Color = [["black","black","black"],["blue","blue","green"]]
                self.Verdict = "Passed"
                
            else:
                self.Output = [["Sleep","WakeUp","Failed"]]
                self.Color = [["black","black","black"],["blue","blue","red"]]
                self.Verdict = "Failed"
                
            ```
        - `Operation` **Operation**
      - `MainLibrary.IfThenElse` **_WakeUp_**
        - condition: `self.NM_State=="WakeUp"`
        - condition: `self.NM_State=="WakeUp"`
        - condition: `self.NM_State=="WakeUp"`
        - `MainLibrary.Serial` **Serial2**
          - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_C_NCM2/TX/StopStartSts`
            - param `Value` (in=True out=False) = `0`
          - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/NPS_INFO/TX/ParkingLightsCommand`
            - param `Value` (in=True out=False) = `0`
          - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/BRAKE_FE3/TX/NFR_Speed_FA`
            - param `Value` (in=True out=False) = `0`
          - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/BRAKE_FE3/TX/NFR_Speed_FA_FailSts`
            - param `Value` (in=True out=False) = `0`
          - `Standard.LibraryLinkBlock` **Write5** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Klemmensteuerung/A44_Terminal_15_switch/Control/Value`
            - param `Value` (in=True out=False) = `0`
          - `Standard.LibraryLinkBlock` **Write6** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Klemmensteuerung/A47_Terminal_15_redundant_switch/Control/Value`
            - param `Value` (in=True out=False) = `1`
          - `Standard.LibraryLinkBlock` **Write7** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Klemmensteuerung/A54_Terminal_S_switch/Control/Value`
            - param `Value` (in=True out=False) = `1`
          - `Standard.LibraryLinkBlock` **Write8** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_C_NCM2/TX/EngineSts`
            - param `Value` (in=True out=False) = `1`
        - `MainLibrary.Serial` **Serial**
          - `MainLibrary.Range` **Range**
            - param `Value` (in=True out=True) = `0.0`
            - `MainLibrary.Exec` **Exec**
              - python:
                ```python
                self.Path = self.Current[1]
                self.Value = float(self.Current[2])
                ```
            - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
              - param `Value` (in=True out=False) = `None`
          - `Standard.LibraryLinkBlock` **Read** -> `XIL API Convenience.Read`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/NWM_NBC/RX/SystemCommand`
            - param `Value` (in=0 out=1) = `3L`
            - param `OfflineValue` (in=True out=False) = `None`
        - `Report.AddTable` **AddTable**
        - `MainLibrary.Exec` **Exec**
          - python:
            ```python
            if self.Read == 2:
                self.Output = [["WakeUp","WakeUp","Passed"]]
                self.Color = [["black","black","black"],["blue","blue","green"]]
                self.Verdict = "Passed"
                
            else:
                self.Output = [["Wakeup","Sleep","Failed"]]
                self.Color = [["black","black","black"],["blue","blue","red"]]
                self.Verdict = "Failed"
                
            ```
        - `Operation` **Operation**
    - `Report.AddTable` **AddTable**
    - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
      - attr: State=PrototypeInstance
      - param `Attributes` (in=True out=False) = `{}`
  - `MainLibrary.Serial` **Serial**
    - condition: `self.Vehicle_Variant == '167'`
    - condition: `self.NM_State=="Sleep"`
    - condition: `self.Hazard_Status == 1`
    - condition: `self.NM_State=="WakeUp"`
    - condition: `self.NM_State=="Sleep"`
    - condition: `self.Hazard_Status == 1`
    - condition: `self.NM_State=="WakeUp"`
    - param `SWVersion` (in=True out=True) = `167_C0.1.1`
    - param `Vehicle_Variant` (in=True out=True) = `167`
    - `MainLibrary.Serial` **SW_Version**
      - `MainLibrary.Serial` **Serial**
        - param `SW_Version` (in=True out=True) = `167_C0.1.1`
        - param `List` (in=True out=True) = `['167_C0.1.1 V001']`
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
                
            #print String_Data
            
            self.List[0] = self.List[0]+" V0"+String_Data
            
            #print self.List
            
            ```
        - `Report.AddTable` **AddTable**
    - `MainLibrary.Exec` **Exec**
      - python:
        ```python
        #print self.SWVersion
        
        SWVersion_String_Elements = self.SWVersion.split("_")
        
        #print SWVersion_String_Elements
        
        self.Vehicle_Variant = SWVersion_String_Elements[0]
        
        #print self.Vehicle_Variant
        ```
    - `MainLibrary.IfThenElse` **IfThenElse**
      - condition: `self.Vehicle_Variant == '167'`
      - condition: `self.NM_State=="Sleep"`
      - condition: `self.Hazard_Status == 1`
      - condition: `self.NM_State=="WakeUp"`
      - condition: `self.Vehicle_Variant == '167'`
      - condition: `self.Vehicle_Variant == '167'`
      - condition: `self.NM_State=="Sleep"`
      - condition: `self.Hazard_Status == 1`
      - condition: `self.NM_State=="WakeUp"`
      - condition: `self.NM_State=="Sleep"`
      - condition: `self.Hazard_Status == 1`
      - condition: `self.NM_State=="WakeUp"`
      - condition: `self.NM_State=="Sleep"`
      - condition: `self.Hazard_Status == 1`
      - condition: `self.NM_State=="WakeUp"`
      - `MainLibrary.Serial` **_impl_F167**
        - condition: `self.NM_State=="Sleep"`
        - condition: `self.Hazard_Status == 1`
        - condition: `self.NM_State=="WakeUp"`
        - param `Output` (in=True out=True) = `[['Sleep', 'Sleep', 'Passed']]`
        - param `Color` (in=True out=True) = `[['black', 'black', 'black'], ['blue', 'blue', 'green']]`
        - param `Verdict` (in=True out=True) = `Passed`
        - `Report.CreateSubreport` **CreateSubreport**
          - condition: `self.NM_State=="Sleep"`
          - condition: `self.Hazard_Status == 1`
          - condition: `self.NM_State=="WakeUp"`
          - `MainLibrary.IfThenElse` **_Sleep_**
            - condition: `self.NM_State=="Sleep"`
            - condition: `self.Hazard_Status == 1`
            - condition: `self.NM_State=="Sleep"`
            - condition: `self.NM_State=="Sleep"`
            - condition: `self.Hazard_Status == 1`
            - `MainLibrary.Serial` **KeyOff**
              - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_C_NCM2/TX/StopStartSts`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/NPS_INFO/TX/ParkingLightsCommand`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/BRAKE_FE3/TX/NFR_Speed_FA`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/BRAKE_FE3/TX/NFR_Speed_FA_FailSts`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write5** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Klemmensteuerung/A44_Terminal_15_switch/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write6** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Klemmensteuerung/A47_Terminal_15_redundant_switch/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write7** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Klemmensteuerung/A54_Terminal_S_switch/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write8** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_C_NCM2/TX/EngineSts`
                - param `Value` (in=True out=False) = `0`
            - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
              - param `Time` (in=True out=True) = `1`
            - `MainLibrary.Serial` **Hazard_Logic_Check**
              - condition: `self.Hazard_Status == 1`
              - param `Hazard_Status` (in=True out=True) = `0L`
              - `Standard.LibraryLinkBlock` **Read1** -> `XIL API Convenience.Read`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/VEHSTAT/RX/HazardLightSts`
                - param `Value` (in=0 out=1) = `3L`
                - param `OfflineValue` (in=True out=False) = `None`
              - `MainLibrary.IfThenElse` **IfThenElse**
                - condition: `self.Hazard_Status == 1`
                - condition: `self.Hazard_Status == 1`
                - condition: `self.Hazard_Status == 1`
                - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Blinker_Warnblinker/C42_hazard_lights_on_request_button/Control/Value`
                  - param `Value` (in=True out=False) = `0`
                - `MainLibrary.Sleep` **Sleep**
                - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Blinker_Warnblinker/C42_hazard_lights_on_request_button/Control/Value`
                  - param `Value` (in=True out=False) = `1`
                - `MainLibrary.Sleep` **Sleep1**
                - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Blinker_Warnblinker/C42_hazard_lights_on_request_button/Control/Value`
                  - param `Value` (in=True out=False) = `0`
                - `Operation` **Operation**
            - `MainLibrary.Serial` **NM_Messages**
              - `MainLibrary.Range` **Range**
                - param `Path` (in=True out=True) = `()://Model Root/IOUserInterface/BCM/Cockpittaster/C59_security_pawl_insertion_status_signal/Control/Value`
                - param `Value` (in=True out=True) = `0.0`
                - `MainLibrary.Exec` **Exec**
                  - python:
                    ```python
                    self.Path = self.Current[1]
                    self.Value = float(self.Current[2])
                    ```
                - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/NWM_MKF/TX/NWM_MKF_Enable`
                  - param `Value` (in=True out=False) = `None`
              - `Standard.LibraryLinkBlock` **Wait2** -> `BCM Common Library.Wait`
                - param `Time` (in=True out=True) = `45`
              - `Standard.LibraryLinkBlock` **Read** -> `XIL API Convenience.Read`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/NWM_NBC/RX/SystemCommand`
                - param `Value` (in=0 out=1) = `3L`
                - param `OfflineValue` (in=True out=False) = `None`
            - `Report.AddTable` **AddTable**
            - `MainLibrary.Exec` **Exec**
              - python:
                ```python
                if self.Read == 3:
                    self.Output = [["Sleep","Sleep","Passed"]]
                    self.Color = [["black","black","black"],["blue","blue","green"]]
                    self.Verdict = "Passed"
                    
                else:
                    self.Output = [["Sleep","WakeUp","Failed"]]
                    self.Color = [["black","black","black"],["blue","blue","red"]]
                    self.Verdict = "Failed"
                    
                ```
            - `Operation` **Operation**
          - `MainLibrary.IfThenElse` **_WakeUp_**
            - condition: `self.NM_State=="WakeUp"`
            - condition: `self.NM_State=="WakeUp"`
            - condition: `self.NM_State=="WakeUp"`
            - `MainLibrary.Serial` **Serial2**
              - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_C_NCM2/TX/StopStartSts`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/NPS_INFO/TX/ParkingLightsCommand`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/BRAKE_FE3/TX/NFR_Speed_FA`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/BRAKE_FE3/TX/NFR_Speed_FA_FailSts`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write5** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Klemmensteuerung/A44_Terminal_15_switch/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write6** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Klemmensteuerung/A47_Terminal_15_redundant_switch/Control/Value`
                - param `Value` (in=True out=False) = `1`
              - `Standard.LibraryLinkBlock` **Write7** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Klemmensteuerung/A54_Terminal_S_switch/Control/Value`
                - param `Value` (in=True out=False) = `1`
              - `Standard.LibraryLinkBlock` **Write8** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_C_NCM2/TX/EngineSts`
                - param `Value` (in=True out=False) = `1`
            - `MainLibrary.Serial` **Serial**
              - `MainLibrary.Range` **Range**
                - param `Path` (in=True out=True) = `()://BusSystems/CAN/C1_CAN/WAKE_C_NCM/TX/WakeReq_NCM`
                - param `Value` (in=True out=True) = `1.0`
                - `MainLibrary.Exec` **Exec**
                  - python:
                    ```python
                    self.Path = self.Current[1]
                    self.Value = float(self.Current[2])
                    ```
                - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/WAKE_C_NCM/TX/WakeReq_NCM`
                  - param `Value` (in=True out=False) = `None`
              - `Standard.LibraryLinkBlock` **Read** -> `XIL API Convenience.Read`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/NWM_NBC/RX/SystemCommand`
                - param `Value` (in=0 out=1) = `3L`
                - param `OfflineValue` (in=True out=False) = `None`
            - `Report.AddTable` **AddTable**
            - `MainLibrary.Exec` **Exec**
              - python:
                ```python
                if self.Read == 2:
                    self.Output = [["WakeUp","WakeUp","Passed"]]
                    self.Color = [["black","black","black"],["blue","blue","green"]]
                    self.Verdict = "Passed"
                    
                else:
                    self.Output = [["Wakeup","Sleep","Failed"]]
                    self.Color = [["black","black","black"],["blue","blue","red"]]
                    self.Verdict = "Failed"
                    
                ```
            - `Operation` **Operation**
        - `Report.AddTable` **AddTable**
        - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
          - attr: State=PrototypeInstance
          - param `Attributes` (in=True out=False) = `{}`
      - `MainLibrary.Serial` **_impl_F175**
        - condition: `self.NM_State=="Sleep"`
        - condition: `self.Hazard_Status == 1`
        - condition: `self.NM_State=="WakeUp"`
        - param `Output` (in=True out=True) = `[]`
        - param `Color` (in=True out=True) = `[]`
        - `Report.CreateSubreport` **CreateSubreport**
          - condition: `self.NM_State=="Sleep"`
          - condition: `self.Hazard_Status == 1`
          - condition: `self.NM_State=="WakeUp"`
          - `MainLibrary.IfThenElse` **_Sleep_**
            - condition: `self.NM_State=="Sleep"`
            - condition: `self.Hazard_Status == 1`
            - condition: `self.NM_State=="Sleep"`
            - condition: `self.NM_State=="Sleep"`
            - condition: `self.Hazard_Status == 1`
            - `MainLibrary.Serial` **KeyOff**
              - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_C_NCM2/TX/StopStartSts`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/NPS_INFO/TX/ParkingLightsCommand`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/BRAKE_FE3/TX/NFR_Speed_FA`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/BRAKE_FE3/TX/NFR_Speed_FA_FailSts`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write5** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Klemmensteuerung/A44_Terminal_15_switch/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write6** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Klemmensteuerung/A47_Terminal_15_redundant_switch/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write7** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Klemmensteuerung/A54_Terminal_S_switch/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write8** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_C_NCM2/TX/EngineSts`
                - param `Value` (in=True out=False) = `0`
            - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
              - param `Time` (in=True out=True) = `1`
            - `MainLibrary.Serial` **Hazard_Logic_Check**
              - condition: `self.Hazard_Status == 1`
              - param `Hazard_Status` (in=True out=True) = `0`
              - `Standard.LibraryLinkBlock` **Read1** -> `XIL API Convenience.Read`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/VEHSTAT/RX/HazardLightSts`
                - param `Value` (in=0 out=1) = `3L`
                - param `OfflineValue` (in=True out=False) = `None`
              - `MainLibrary.IfThenElse` **IfThenElse**
                - condition: `self.Hazard_Status == 1`
                - condition: `self.Hazard_Status == 1`
                - condition: `self.Hazard_Status == 1`
                - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Blinker_Warnblinker/C42_hazard_lights_on_request_button/Control/Value`
                  - param `Value` (in=True out=False) = `0`
                - `MainLibrary.Sleep` **Sleep**
                - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Blinker_Warnblinker/C42_hazard_lights_on_request_button/Control/Value`
                  - param `Value` (in=True out=False) = `1`
                - `MainLibrary.Sleep` **Sleep1**
                - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Blinker_Warnblinker/C42_hazard_lights_on_request_button/Control/Value`
                  - param `Value` (in=True out=False) = `0`
                - `Operation` **Operation**
            - `MainLibrary.Serial` **NM_Messages**
              - `MainLibrary.Range` **Range**
                - param `Value` (in=True out=True) = `0.0`
                - `MainLibrary.Exec` **Exec**
                  - python:
                    ```python
                    self.Path = self.Current[1]
                    self.Value = float(self.Current[2])
                    ```
                - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                  - param `Value` (in=True out=False) = `None`
              - `Standard.LibraryLinkBlock` **Wait2** -> `BCM Common Library.Wait`
                - param `Time` (in=True out=True) = `45`
              - `Standard.LibraryLinkBlock` **Read** -> `XIL API Convenience.Read`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/NWM_NBC/RX/SystemCommand`
                - param `Value` (in=0 out=1) = `3L`
                - param `OfflineValue` (in=True out=False) = `None`
            - `Report.AddTable` **AddTable**
            - `MainLibrary.Exec` **Exec**
              - python:
                ```python
                if self.Read == 3:
                    self.Output = [["Sleep","Sleep","Passed"]]
                    self.Color = [["black","black","black"],["blue","blue","green"]]
                    self.Verdict = "Passed"
                    
                else:
                    self.Output = [["Sleep","WakeUp","Failed"]]
                    self.Color = [["black","black","black"],["blue","blue","red"]]
                    self.Verdict = "Failed"
                    
                ```
            - `Operation` **Operation**
          - `MainLibrary.IfThenElse` **_WakeUp_**
            - condition: `self.NM_State=="WakeUp"`
            - condition: `self.NM_State=="WakeUp"`
            - condition: `self.NM_State=="WakeUp"`
            - `MainLibrary.Serial` **Serial2**
              - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_C_NCM2/TX/StopStartSts`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/NPS_INFO/TX/ParkingLightsCommand`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/BRAKE_FE3/TX/NFR_Speed_FA`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/BRAKE_FE3/TX/NFR_Speed_FA_FailSts`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write5** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Klemmensteuerung/A44_Terminal_15_switch/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write6** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Klemmensteuerung/A47_Terminal_15_redundant_switch/Control/Value`
                - param `Value` (in=True out=False) = `1`
              - `Standard.LibraryLinkBlock` **Write7** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Klemmensteuerung/A54_Terminal_S_switch/Control/Value`
                - param `Value` (in=True out=False) = `1`
              - `Standard.LibraryLinkBlock` **Write8** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_C_NCM2/TX/EngineSts`
                - param `Value` (in=True out=False) = `1`
            - `MainLibrary.Serial` **Serial**
              - `MainLibrary.Range` **Range**
                - param `Value` (in=True out=True) = `0.0`
                - `MainLibrary.Exec` **Exec**
                  - python:
                    ```python
                    self.Path = self.Current[1]
                    self.Value = float(self.Current[2])
                    ```
                - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                  - param `Value` (in=True out=False) = `None`
              - `Standard.LibraryLinkBlock` **Read** -> `XIL API Convenience.Read`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/NWM_NBC/RX/SystemCommand`
                - param `Value` (in=0 out=1) = `3L`
                - param `OfflineValue` (in=True out=False) = `None`
            - `Report.AddTable` **AddTable**
            - `MainLibrary.Exec` **Exec**
              - python:
                ```python
                if self.Read == 2:
                    self.Output = [["WakeUp","WakeUp","Passed"]]
                    self.Color = [["black","black","black"],["blue","blue","green"]]
                    self.Verdict = "Passed"
                    
                else:
                    self.Output = [["Wakeup","Sleep","Failed"]]
                    self.Color = [["black","black","black"],["blue","blue","red"]]
                    self.Verdict = "Failed"
                    
                ```
            - `Operation` **Operation**
        - `Report.AddTable` **AddTable**
        - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
          - attr: State=PrototypeInstance
          - param `Attributes` (in=True out=False) = `{}`
