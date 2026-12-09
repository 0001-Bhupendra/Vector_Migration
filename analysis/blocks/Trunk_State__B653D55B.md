# Trunk_State

Source: `B653D55B-CCF0-4EFF-A206-6C8F5BBE693A.tbx`

- `MainLibrary.Serial` **Trunk_State**
  - condition: `self.LockValidData == 1`
  - condition: `self.Vehicle_Variant == '167'`
  - condition: `self.Trunk_State == 'Open'`
  - condition: `self.Trunk_Sts_Value == 0`
  - condition: `self.Trunk_Sts_Value == 1`
  - condition: `self.Trunk_State == 'Open'`
  - condition: `self.Trunk_Sts_Value == 0`
  - condition: `self.Trunk_Sts_Value == 1`
  - `MainLibrary.Serial` **F175**
    - condition: `self.LockValidData == 1`
    - condition: `self.Vehicle_Variant == '167'`
    - condition: `self.Trunk_State == 'Open'`
    - condition: `self.Trunk_Sts_Value == 0`
    - condition: `self.Trunk_Sts_Value == 1`
    - condition: `self.Trunk_State == 'Open'`
    - condition: `self.Trunk_Sts_Value == 0`
    - condition: `self.Trunk_Sts_Value == 1`
    - param `Trunk_State` (in=True out=True) = `Open`
    - param `Trunk_Sts_Value` (in=True out=True) = `0L`
    - param `Print_Result` (in=True out=True) = `[[u'Open', 'Open', 'Passed']]`
    - param `Color` (in=True out=True) = `[['black', 'black', 'black', 'black'], ['black', 'blue', 'green']]`
    - param `Verdict` (in=True out=True) = `Passed`
    - param `Message` (in=True out=True) = `Trunk is in opened state`
    - param `Trunk_Sts_Value_1` (in=True out=True) = `1L`
    - param `SWVersion` (in=True out=True) = `167_C0.1.1`
    - param `Vehicle_Variant` (in=True out=True) = `167`
    - `MainLibrary.Serial` **SW_Version**
      - `MainLibrary.Serial` **Serial**
        - param `ResultData` (in=True out=True) = `{}`
        - param `SW_Version` (in=True out=True) = `167_C0.1.1`
        - param `List` (in=True out=True) = `['167_C0.1.1 V001']`
        - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
          - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
          - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
          - param `PDU` (in=1 out=0) = `[u'0x22', u'0xF1', u'0x81']`
          - param `ResultData` (in=0 out=1) = `{}`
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
          - param `ResultData` (in=0 out=1) = `{}`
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
    - `MainLibrary.Serial` **Lock_Validity_Signal** **[DISABLED]**
      - condition: `self.LockValidData == 1`
      - param `LockValidData` (in=True out=True) = `0L`
      - `Standard.LibraryLinkBlock` **Read** -> `XIL API Convenience.Read`
        - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_DOORS/RX/STS_DRS_VPSLockValidData`
        - param `Value` (in=0 out=1) = `1L`
        - param `OfflineValue` (in=True out=False) = `1L`
      - `MainLibrary.IfThenElse` **IfThenElse**
        - condition: `self.LockValidData == 1`
        - condition: `self.LockValidData == 1`
        - condition: `self.LockValidData == 1`
        - `MainLibrary.Serial` **Door_State**
          - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELL/TX/STS_LH_DoorStatus`
            - param `Value` (in=True out=False) = `1`
          - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELR/TX/STS_RH_DoorStatus`
            - param `Value` (in=True out=False) = `1`
          - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERL/TX/STS_LV_DoorStatus`
            - param `Value` (in=True out=False) = `1`
          - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERR/TX/STS_RV_DoorStatus`
            - param `Value` (in=True out=False) = `1`
        - `MainLibrary.Exec` **Exec2**
          - python:
            ```python
            print '***Doors closed***'
            ```
        - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
          - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
          - param `Value` (in=True out=False) = `14`
        - `MainLibrary.Serial` **Latch**
          - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELL/TX/STS_LH_Latch`
            - param `Value` (in=True out=False) = `1`
          - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELR/TX/STS_RH_Latch`
            - param `Value` (in=True out=False) = `1`
          - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERL/TX/STS_LV_Latch`
            - param `Value` (in=True out=False) = `1`
          - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERR/TX/STS_RV_Latch`
            - param `Value` (in=True out=False) = `1`
        - `MainLibrary.Exec` **Exec1**
          - python:
            ```python
            print '***Latches unlocked***'
            ```
        - `MainLibrary.Serial` **TrunkClose**
          - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A53_trunk_opening_request_internal_button/Control/Value`
            - param `Value` (in=True out=False) = `1`
          - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `3`
          - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A53_trunk_opening_request_internal_button/Control/Value`
            - param `Value` (in=True out=False) = `0`
          - `Standard.LibraryLinkBlock` **Wait1** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `0.8`
          - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Aussenlicht_Heck/C41_trunk_power_striker_extended_switch/Control/Value`
            - param `Value` (in=True out=False) = `0`
          - `Standard.LibraryLinkBlock` **Wait2** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `0.2`
          - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A49_trunk_latch_ajar_switch/Control/Value`
            - param `Value` (in=True out=False) = `0`
          - `Standard.LibraryLinkBlock` **Wait3** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `0.2`
          - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A49_trunk_latch_ajar_switch/Control/Value`
            - param `Value` (in=True out=False) = `1`
          - `Standard.LibraryLinkBlock` **Wait4** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `0.3`
          - `Standard.LibraryLinkBlock` **Write5** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Aussenlicht_Heck/C41_trunk_power_striker_extended_switch/Control/Value`
            - param `Value` (in=True out=False) = `1`
          - `Standard.LibraryLinkBlock` **Wait5** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `0.2`
          - `Standard.LibraryLinkBlock` **Write6** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A49_trunk_latch_ajar_switch/Control/Value`
            - param `Value` (in=True out=False) = `0`
          - `Standard.LibraryLinkBlock` **Wait6** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `0.3`
          - `Standard.LibraryLinkBlock` **Write7** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Gangwahl/P_Verriegelt@S_State/Control/Value`
            - param `Value` (in=True out=False) = `1`
          - `Standard.LibraryLinkBlock` **Wait7** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `1`
          - `Standard.LibraryLinkBlock` **Write8** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Gangwahl/P_Verriegelt@S_State/Control/Value`
            - param `Value` (in=True out=False) = `0`
        - `MainLibrary.Serial` **TrunkClose1**
          - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A53_trunk_opening_request_internal_button/Control/Value`
            - param `Value` (in=True out=False) = `1`
          - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `3`
          - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A53_trunk_opening_request_internal_button/Control/Value`
            - param `Value` (in=True out=False) = `0`
          - `Standard.LibraryLinkBlock` **Wait1** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `0.8`
          - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Aussenlicht_Heck/C41_trunk_power_striker_extended_switch/Control/Value`
            - param `Value` (in=True out=False) = `0`
          - `Standard.LibraryLinkBlock` **Wait2** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `0.2`
          - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A49_trunk_latch_ajar_switch/Control/Value`
            - param `Value` (in=True out=False) = `0`
          - `Standard.LibraryLinkBlock` **Wait3** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `0.2`
          - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A49_trunk_latch_ajar_switch/Control/Value`
            - param `Value` (in=True out=False) = `1`
          - `Standard.LibraryLinkBlock` **Wait4** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `0.3`
          - `Standard.LibraryLinkBlock` **Write5** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Aussenlicht_Heck/C41_trunk_power_striker_extended_switch/Control/Value`
            - param `Value` (in=True out=False) = `1`
          - `Standard.LibraryLinkBlock` **Wait5** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `0.2`
          - `Standard.LibraryLinkBlock` **Write6** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A49_trunk_latch_ajar_switch/Control/Value`
            - param `Value` (in=True out=False) = `0`
          - `Standard.LibraryLinkBlock` **Wait6** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `0.3`
          - `Standard.LibraryLinkBlock` **Write7** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Gangwahl/P_Verriegelt@S_State/Control/Value`
            - param `Value` (in=True out=False) = `1`
          - `Standard.LibraryLinkBlock` **Wait7** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `1`
          - `Standard.LibraryLinkBlock` **Write8** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Gangwahl/P_Verriegelt@S_State/Control/Value`
            - param `Value` (in=True out=False) = `0`
        - `MainLibrary.Exec` **Exec4**
          - python:
            ```python
            print '***Trunk Closed***'
            ```
        - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
          - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
          - param `Value` (in=True out=False) = `17`
        - `MainLibrary.Serial` **Latch1**
          - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELL/TX/STS_LH_Latch`
            - param `Value` (in=True out=False) = `2`
          - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `0`
          - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELR/TX/STS_RH_Latch`
            - param `Value` (in=True out=False) = `2`
          - `Standard.LibraryLinkBlock` **Wait1** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `0`
          - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERL/TX/STS_LV_Latch`
            - param `Value` (in=True out=False) = `2`
          - `Standard.LibraryLinkBlock` **Wait2** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `0`
          - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERR/TX/STS_RV_Latch`
            - param `Value` (in=True out=False) = `2`
          - `Standard.LibraryLinkBlock` **Wait3** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `1`
        - `MainLibrary.Exec` **Exec3**
          - python:
            ```python
            print '***Doors locked in order to set lock validity signal to valid***'
            ```
        - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
          - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
          - param `Value` (in=True out=False) = `14`
        - `MainLibrary.Serial` **Latch2**
          - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELL/TX/STS_LH_Latch`
            - param `Value` (in=True out=False) = `1`
          - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELR/TX/STS_RH_Latch`
            - param `Value` (in=True out=False) = `1`
          - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERL/TX/STS_LV_Latch`
            - param `Value` (in=True out=False) = `1`
          - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERR/TX/STS_RV_Latch`
            - param `Value` (in=True out=False) = `1`
        - `MainLibrary.Exec` **Exec5**
          - python:
            ```python
            print '***Doors Unlocked***'
            ```
        - `Standard.LibraryLinkBlock` **Read** -> `XIL API Convenience.Read`
          - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_DOORS/RX/STS_DRS_VPSLockValidData`
          - param `Value` (in=0 out=1) = `1L`
          - param `OfflineValue` (in=True out=False) = `1L`
        - `MainLibrary.Exec` **Exec**
          - python:
            ```python
            print '----------------------------------'
            print 'so_sys_F092_STS_DRS_VPSLockValidData = ' + str(self.LockValidData)
            print '----------------------------------'
            print 'Lock validity signal is set to valid. Lock unlock commands accepted'
            ```
        - `MainLibrary.Exec` **Exec**
          - python:
            ```python
            print '----------------------------------'
            print 'so_sys_F092_STS_DRS_VPSLockValidData = ' + str(self.LockValidData)
            print '----------------------------------'
            print 'Lock validity signal is set to valid. Lock unlock commands accepted'
            ```
    - `MainLibrary.IfThenElse` **IfThenElse1**
      - condition: `self.Vehicle_Variant == '167'`
      - condition: `self.Trunk_State == 'Open'`
      - condition: `self.Trunk_Sts_Value == 0`
      - condition: `self.Trunk_Sts_Value == 1`
      - condition: `self.Vehicle_Variant == '167'`
      - condition: `self.Vehicle_Variant == '167'`
      - condition: `self.Trunk_State == 'Open'`
      - condition: `self.Trunk_Sts_Value == 0`
      - condition: `self.Trunk_Sts_Value == 1`
      - condition: `self.Trunk_State == 'Open'`
      - condition: `self.Trunk_Sts_Value == 0`
      - condition: `self.Trunk_Sts_Value == 1`
      - condition: `self.Trunk_State == 'Open'`
      - condition: `self.Trunk_Sts_Value == 0`
      - condition: `self.Trunk_Sts_Value == 1`
      - `MainLibrary.IfThenElse` **f167**
        - condition: `self.Trunk_State == 'Open'`
        - condition: `self.Trunk_Sts_Value == 0`
        - condition: `self.Trunk_State == 'Open'`
        - condition: `self.Trunk_State == 'Open'`
        - condition: `self.Trunk_Sts_Value == 0`
        - condition: `self.Trunk_Sts_Value == 1`
        - condition: `self.Trunk_Sts_Value == 1`
        - `MainLibrary.Serial` **Serial**
          - condition: `self.Trunk_Sts_Value == 0`
          - `Standard.LibraryLinkBlock` **Read** -> `XIL API Convenience.Read`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_B_CAN/RX/TrunkSts`
            - param `Value` (in=0 out=1) = `1L`
            - param `OfflineValue` (in=True out=False) = `1L`
          - `MainLibrary.IfThenElse` **IfThenElse**
            - condition: `self.Trunk_Sts_Value == 0`
            - condition: `self.Trunk_Sts_Value == 0`
            - condition: `self.Trunk_Sts_Value == 0`
            - `Standard.LibraryLinkBlock` **Proxy_write_8** -> `Project_Library_F175.Proxy_write`
              - param `Parameter` (in=True out=True) = `TrunkPosition`
              - param `Value` (in=True out=True) = `1`
            - `MainLibrary.Serial` **Door_State**
              - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELL/TX/STS_LH_DoorStatus`
                - param `Value` (in=True out=False) = `1`
              - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELR/TX/STS_RH_DoorStatus`
                - param `Value` (in=True out=False) = `1`
              - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write` **[DISABLED]**
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERL/TX/STS_LV_DoorStatus`
                - param `Value` (in=True out=False) = `1`
              - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write` **[DISABLED]**
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERR/TX/STS_RV_DoorStatus`
                - param `Value` (in=True out=False) = `1`
              - `MainLibrary.Exec` **Exec2**
                - python:
                  ```python
                  print '***Doors closed***'
                  ```
            - `MainLibrary.Serial` **Serial**
              - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `0`
              - `MainLibrary.Serial` **Latch1**
                - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELL/TX/STS_LH_Latch`
                  - param `Value` (in=True out=False) = `2`
                - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELR/TX/STS_RH_Latch`
                  - param `Value` (in=True out=False) = `2`
                - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write` **[DISABLED]**
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERL/TX/STS_LV_Latch`
                  - param `Value` (in=True out=False) = `2`
                - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write` **[DISABLED]**
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERR/TX/STS_RV_Latch`
                  - param `Value` (in=True out=False) = `2`
              - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `14`
              - `MainLibrary.Serial` **Latch**
                - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELL/TX/STS_LH_Latch`
                  - param `Value` (in=True out=False) = `1`
                - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELR/TX/STS_RH_Latch`
                  - param `Value` (in=True out=False) = `1`
                - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write` **[DISABLED]**
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERL/TX/STS_LV_Latch`
                  - param `Value` (in=True out=False) = `1`
                - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write` **[DISABLED]**
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERR/TX/STS_RV_Latch`
                  - param `Value` (in=True out=False) = `1`
              - `MainLibrary.Exec` **Exec1**
                - python:
                  ```python
                  print '***Latches unlocked***'
                  ```
              - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `0`
            - `MainLibrary.Serial` **TrunkOpen**
              - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A53_trunk_opening_request_internal_button/Control/Value`
                - param `Value` (in=True out=False) = `1`
              - `MainLibrary.Sleep` **Sleep3**
              - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A53_trunk_opening_request_internal_button/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `MainLibrary.Sleep` **Sleep**
              - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A49_trunk_latch_ajar_switch/Control/Value`
                - param `Value` (in=True out=False) = `1`
              - `MainLibrary.Sleep` **Sleep1**
              - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Aussenlicht_Heck/C41_trunk_power_striker_extended_switch/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `MainLibrary.Sleep` **Sleep2**
              - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Aussenlicht_Heck/C41_trunk_power_striker_extended_switch/Control/Value`
                - param `Value` (in=True out=False) = `1`
            - `Operation` **Operation**
          - `Standard.LibraryLinkBlock` **Read1** -> `XIL API Convenience.Read`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_B_CAN/RX/TrunkSts`
            - param `Value` (in=0 out=1) = `1L`
            - param `OfflineValue` (in=True out=False) = `1L`
          - `MainLibrary.Exec` **Exec**
            - python:
              ```python
              print 'so_sys_F301_NBC_TrunkSts = ' + str(self.Trunk_Sts_Value_1)
              ```
        - `MainLibrary.Serial` **Serial**
          - condition: `self.Trunk_Sts_Value == 1`
          - `Standard.LibraryLinkBlock` **Read** -> `XIL API Convenience.Read`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_B_CAN/RX/TrunkSts`
            - param `Value` (in=0 out=1) = `1L`
            - param `OfflineValue` (in=True out=False) = `1L`
          - `MainLibrary.IfThenElse` **IfThenElse**
            - condition: `self.Trunk_Sts_Value == 1`
            - condition: `self.Trunk_Sts_Value == 1`
            - condition: `self.Trunk_Sts_Value == 1`
            - `MainLibrary.Serial` **Door_State**
              - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELL/TX/STS_LH_DoorStatus`
                - param `Value` (in=True out=False) = `1`
              - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELR/TX/STS_RH_DoorStatus`
                - param `Value` (in=True out=False) = `1`
              - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write` **[DISABLED]**
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERL/TX/STS_LV_DoorStatus`
                - param `Value` (in=True out=False) = `1`
              - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write` **[DISABLED]**
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERR/TX/STS_RV_DoorStatus`
                - param `Value` (in=True out=False) = `1`
              - `MainLibrary.Exec` **Exec2**
                - python:
                  ```python
                  print '***Doors closed***'
                  
                  ```
            - `MainLibrary.Serial` **Serial**
              - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `0`
              - `MainLibrary.Serial` **Latch1**
                - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELL/TX/STS_LH_Latch`
                  - param `Value` (in=True out=False) = `2`
                - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELR/TX/STS_RH_Latch`
                  - param `Value` (in=True out=False) = `2`
                - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write` **[DISABLED]**
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERL/TX/STS_LV_Latch`
                  - param `Value` (in=True out=False) = `2`
                - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write` **[DISABLED]**
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERR/TX/STS_RV_Latch`
                  - param `Value` (in=True out=False) = `2`
              - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `14`
              - `MainLibrary.Serial` **Latch**
                - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELL/TX/STS_LH_Latch`
                  - param `Value` (in=True out=False) = `1`
                - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELR/TX/STS_RH_Latch`
                  - param `Value` (in=True out=False) = `1`
                - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write` **[DISABLED]**
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERL/TX/STS_LV_Latch`
                  - param `Value` (in=True out=False) = `1`
                - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write` **[DISABLED]**
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERR/TX/STS_RV_Latch`
                  - param `Value` (in=True out=False) = `1`
              - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `0`
              - `MainLibrary.Exec` **Exec1**
                - python:
                  ```python
                  print '***Latches unlocked***'
                  ```
            - `MainLibrary.Serial` **TrunkClose**
              - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A53_trunk_opening_request_internal_button/Control/Value`
                - param `Value` (in=True out=False) = `1`
              - `MainLibrary.Sleep` **Sleep**
              - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A53_trunk_opening_request_internal_button/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `MainLibrary.Sleep` **Sleep1**
              - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Aussenlicht_Heck/C41_trunk_power_striker_extended_switch/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `MainLibrary.Sleep` **Sleep2**
              - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A49_trunk_latch_ajar_switch/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `MainLibrary.Sleep` **Sleep3**
              - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A49_trunk_latch_ajar_switch/Control/Value`
                - param `Value` (in=True out=False) = `1`
              - `MainLibrary.Sleep` **Sleep4**
              - `Standard.LibraryLinkBlock` **Write5** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Aussenlicht_Heck/C41_trunk_power_striker_extended_switch/Control/Value`
                - param `Value` (in=True out=False) = `1`
              - `MainLibrary.Sleep` **Sleep5**
              - `Standard.LibraryLinkBlock` **Write6** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A49_trunk_latch_ajar_switch/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `MainLibrary.Sleep` **Sleep6**
              - `Standard.LibraryLinkBlock` **Write7** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Gangwahl/P_Verriegelt@S_State/Control/Value`
                - param `Value` (in=True out=False) = `1`
              - `MainLibrary.Sleep` **Sleep7**
              - `Standard.LibraryLinkBlock` **Write8** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Gangwahl/P_Verriegelt@S_State/Control/Value`
                - param `Value` (in=True out=False) = `0`
            - `Operation` **Operation**
          - `MainLibrary.Sleep` **Sleep**
          - `Standard.LibraryLinkBlock` **Read1** -> `XIL API Convenience.Read`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_B_CAN/RX/TrunkSts`
            - param `Value` (in=0 out=1) = `1L`
            - param `OfflineValue` (in=True out=False) = `1L`
          - `MainLibrary.Exec` **Exec**
            - python:
              ```python
              print 'so_sys_F301_NBC_TrunkSts = ' + str(self.Trunk_Sts_Value_1)
              ```
      - `MainLibrary.IfThenElse` **F175**
        - condition: `self.Trunk_State == 'Open'`
        - condition: `self.Trunk_Sts_Value == 0`
        - condition: `self.Trunk_State == 'Open'`
        - condition: `self.Trunk_State == 'Open'`
        - condition: `self.Trunk_Sts_Value == 0`
        - condition: `self.Trunk_Sts_Value == 1`
        - condition: `self.Trunk_Sts_Value == 1`
        - `MainLibrary.Serial` **Serial**
          - condition: `self.Trunk_Sts_Value == 0`
          - `Standard.LibraryLinkBlock` **Read** -> `XIL API Convenience.Read`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_B_CAN/RX/TrunkSts`
            - param `Value` (in=0 out=1) = `1L`
            - param `OfflineValue` (in=True out=False) = `1L`
          - `MainLibrary.IfThenElse` **IfThenElse**
            - condition: `self.Trunk_Sts_Value == 0`
            - condition: `self.Trunk_Sts_Value == 0`
            - condition: `self.Trunk_Sts_Value == 0`
            - `MainLibrary.Serial` **Door_State**
              - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELL/TX/STS_LH_DoorStatus`
                - param `Value` (in=True out=False) = `1`
              - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELR/TX/STS_RH_DoorStatus`
                - param `Value` (in=True out=False) = `1`
              - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERL/TX/STS_LV_DoorStatus`
                - param `Value` (in=True out=False) = `1`
              - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERR/TX/STS_RV_DoorStatus`
                - param `Value` (in=True out=False) = `1`
              - `MainLibrary.Exec` **Exec2**
                - python:
                  ```python
                  print '***Doors closed***'
                  ```
            - `MainLibrary.Serial` **Serial**
              - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `0`
              - `MainLibrary.Serial` **Latch1**
                - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELL/TX/STS_LH_Latch`
                  - param `Value` (in=True out=False) = `2`
                - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELR/TX/STS_RH_Latch`
                  - param `Value` (in=True out=False) = `2`
                - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERL/TX/STS_LV_Latch`
                  - param `Value` (in=True out=False) = `2`
                - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERR/TX/STS_RV_Latch`
                  - param `Value` (in=True out=False) = `2`
              - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `14`
              - `MainLibrary.Serial` **Latch**
                - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELL/TX/STS_LH_Latch`
                  - param `Value` (in=True out=False) = `1`
                - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELR/TX/STS_RH_Latch`
                  - param `Value` (in=True out=False) = `1`
                - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERL/TX/STS_LV_Latch`
                  - param `Value` (in=True out=False) = `1`
                - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERR/TX/STS_RV_Latch`
                  - param `Value` (in=True out=False) = `1`
              - `MainLibrary.Exec` **Exec1**
                - python:
                  ```python
                  print '***Latches unlocked***'
                  ```
              - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `0`
            - `MainLibrary.Serial` **TrunkOpen**
              - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A53_trunk_opening_request_internal_button/Control/Value`
                - param `Value` (in=True out=False) = `1`
              - `MainLibrary.Sleep` **Sleep3**
              - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A53_trunk_opening_request_internal_button/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `MainLibrary.Sleep` **Sleep**
              - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A49_trunk_latch_ajar_switch/Control/Value`
                - param `Value` (in=True out=False) = `1`
              - `MainLibrary.Sleep` **Sleep1**
              - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Aussenlicht_Heck/C41_trunk_power_striker_extended_switch/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `MainLibrary.Sleep` **Sleep2**
              - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Aussenlicht_Heck/C41_trunk_power_striker_extended_switch/Control/Value`
                - param `Value` (in=True out=False) = `1`
            - `Operation` **Operation**
          - `Standard.LibraryLinkBlock` **Read1** -> `XIL API Convenience.Read`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_B_CAN/RX/TrunkSts`
            - param `Value` (in=0 out=1) = `1L`
            - param `OfflineValue` (in=True out=False) = `1L`
          - `MainLibrary.Exec` **Exec**
            - python:
              ```python
              print 'so_sys_F301_NBC_TrunkSts = ' + str(self.Trunk_Sts_Value_1)
              ```
        - `MainLibrary.Serial` **Serial**
          - condition: `self.Trunk_Sts_Value == 1`
          - `Standard.LibraryLinkBlock` **Read** -> `XIL API Convenience.Read`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_B_CAN/RX/TrunkSts`
            - param `Value` (in=0 out=1) = `1L`
            - param `OfflineValue` (in=True out=False) = `1L`
          - `MainLibrary.IfThenElse` **IfThenElse**
            - condition: `self.Trunk_Sts_Value == 1`
            - condition: `self.Trunk_Sts_Value == 1`
            - condition: `self.Trunk_Sts_Value == 1`
            - `MainLibrary.Serial` **Door_State**
              - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELL/TX/STS_LH_DoorStatus`
                - param `Value` (in=True out=False) = `1`
              - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELR/TX/STS_RH_DoorStatus`
                - param `Value` (in=True out=False) = `1`
              - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERL/TX/STS_LV_DoorStatus`
                - param `Value` (in=True out=False) = `1`
              - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERR/TX/STS_RV_DoorStatus`
                - param `Value` (in=True out=False) = `1`
              - `MainLibrary.Exec` **Exec2**
                - python:
                  ```python
                  print '***Doors closed***'
                  ```
            - `MainLibrary.Serial` **Serial**
              - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `0`
              - `MainLibrary.Serial` **Latch1**
                - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELL/TX/STS_LH_Latch`
                  - param `Value` (in=True out=False) = `2`
                - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELR/TX/STS_RH_Latch`
                  - param `Value` (in=True out=False) = `2`
                - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERL/TX/STS_LV_Latch`
                  - param `Value` (in=True out=False) = `2`
                - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERR/TX/STS_RV_Latch`
                  - param `Value` (in=True out=False) = `2`
              - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `14`
              - `MainLibrary.Serial` **Latch**
                - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELL/TX/STS_LH_Latch`
                  - param `Value` (in=True out=False) = `1`
                - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ELR/TX/STS_RH_Latch`
                  - param `Value` (in=True out=False) = `1`
                - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERL/TX/STS_LV_Latch`
                  - param `Value` (in=True out=False) = `1`
                - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_ERR/TX/STS_RV_Latch`
                  - param `Value` (in=True out=False) = `1`
              - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `0`
              - `MainLibrary.Exec` **Exec1**
                - python:
                  ```python
                  print '***Latches unlocked***'
                  ```
            - `MainLibrary.Serial` **TrunkClose**
              - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A53_trunk_opening_request_internal_button/Control/Value`
                - param `Value` (in=True out=False) = `1`
              - `MainLibrary.Sleep` **Sleep**
              - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A53_trunk_opening_request_internal_button/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `MainLibrary.Sleep` **Sleep1**
              - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Aussenlicht_Heck/C41_trunk_power_striker_extended_switch/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `MainLibrary.Sleep` **Sleep2**
              - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A49_trunk_latch_ajar_switch/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `MainLibrary.Sleep` **Sleep3**
              - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A49_trunk_latch_ajar_switch/Control/Value`
                - param `Value` (in=True out=False) = `1`
              - `MainLibrary.Sleep` **Sleep4**
              - `Standard.LibraryLinkBlock` **Write5** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Aussenlicht_Heck/C41_trunk_power_striker_extended_switch/Control/Value`
                - param `Value` (in=True out=False) = `1`
              - `MainLibrary.Sleep` **Sleep5**
              - `Standard.LibraryLinkBlock` **Write6** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A49_trunk_latch_ajar_switch/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `MainLibrary.Sleep` **Sleep6**
              - `Standard.LibraryLinkBlock` **Write7** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Gangwahl/P_Verriegelt@S_State/Control/Value`
                - param `Value` (in=True out=False) = `1`
              - `MainLibrary.Sleep` **Sleep7**
              - `Standard.LibraryLinkBlock` **Write8** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Gangwahl/P_Verriegelt@S_State/Control/Value`
                - param `Value` (in=True out=False) = `0`
            - `Operation` **Operation**
          - `MainLibrary.Sleep` **Sleep**
          - `Standard.LibraryLinkBlock` **Read1** -> `XIL API Convenience.Read`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_B_CAN/RX/TrunkSts`
            - param `Value` (in=0 out=1) = `1L`
            - param `OfflineValue` (in=True out=False) = `1L`
          - `MainLibrary.Exec` **Exec**
            - python:
              ```python
              print 'so_sys_F301_NBC_TrunkSts = ' + str(self.Trunk_Sts_Value_1)
              ```
    - `MainLibrary.Exec` **Exec2**
      - python:
        ```python
        Actual_Trunk_State = ''
        
        if self.Trunk_Sts_Value_1 == 1 :
            Actual_Trunk_State = 'Open'
        else:
            Actual_Trunk_State = 'Close'
        
        if self.Trunk_State == 'Open' and self.Trunk_Sts_Value_1 == 1:
            self.Print_Result =  [[self.Trunk_State, Actual_Trunk_State , 'Passed']]
            self.Color = [['black','black','black','black'],['black','blue','green']]
            self.Verdict = 'Passed'
            self.Message = 'Trunk is in opened state, sys_F301_NBC_TrunkSts = 1'
        elif self.Trunk_State == 'Close' and self.Trunk_Sts_Value_1 == 0:
            self.Print_Result =  [[self.Trunk_State, Actual_Trunk_State , 'Passed']]
            self.Color = [['black','black','black','black'],['black','blue','green']]
            self.Verdict = 'Passed'
            self.Message = 'Trunk is in closed state, sys_F301_NBC_TrunkSts = 0'
        elif self.Trunk_State == 'Close' and self.Trunk_Sts_Value_1 == 1:
            self.Print_Result =  [[self.Trunk_State, Actual_Trunk_State , 'Failed']]
            self.Color = [['black','black','black','black'],['black','blue','red']]
            self.Verdict = 'Failed'
            self.Message = 'Trunk is expected to be close but it is in opened state, sys_F301_NBC_TrunkSts = 1'
        else:
            self.Print_Result =  [[self.Trunk_State, Actual_Trunk_State , 'Failed']]
            self.Color = [['black','black','black','black'],['black','blue','red']]
            self.Verdict = 'Failed'
            self.Message = 'Trunk is expected to be open but it is in closed state, sys_F301_NBC_TrunkSts = 0'
        ```
    - `Report.AddTable` **AddTable**
    - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
      - attr: State=PrototypeInstance
      - param `Attributes` (in=True out=False) = `{}`
