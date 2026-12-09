# Init_Sequence

Source: `Init_Sequence.tbx`

- `MainLibrary.Serial` **Init_Sequence**
  - condition: `self.Vehicle_Variant == '167'`
  - condition: `self.LockValidData == 1`
  - condition: `self.Vehicle_Variant == '250'`
  - condition: `self.LockValidData == 1`
  - condition: `self.LockValidData == 1`
  - condition: `self.Vehicle_Variant == '167'`
  - condition: `self.LockValidData == 1`
  - condition: `self.LockValidData == 1`
  - condition: `self.Vehicle_Variant == '167'`
  - condition: `self.LockValidData == 1`
  - condition: `self.Vehicle_Variant == '250'`
  - condition: `self.LockValidData == 1`
  - condition: `self.Vehicle_Variant == '169M'`
  - condition: `self.LockValidData == 1`
  - condition: `self.LockValidData == 1`
  - `MainLibrary.Serial` **Serial_F167** **[DISABLED]**
    - condition: `self.Vehicle_Variant == '167'`
    - condition: `self.LockValidData == 1`
    - condition: `self.Vehicle_Variant == '250'`
    - condition: `self.LockValidData == 1`
    - condition: `self.LockValidData == 1`
    - param `SWVersion` (in=True out=True) = `250_C0.1.0`
    - param `Vehicle_Variant` (in=True out=True) = `250`
    - `MainLibrary.Serial` **SW_Version**
      - `MainLibrary.Serial` **Serial**
        - param `SW_Version` (in=True out=True) = `167_C0.1.1`
        - param `List` (in=True out=True) = `['250_C0.1.0 V001']`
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
    - `MainLibrary.IfThenElse` **IfThenElse**
      - condition: `self.Vehicle_Variant == '167'`
      - condition: `self.LockValidData == 1`
      - condition: `self.Vehicle_Variant == '167'`
      - condition: `self.Vehicle_Variant == '167'`
      - condition: `self.LockValidData == 1`
      - condition: `self.Vehicle_Variant == '250'`
      - condition: `self.LockValidData == 1`
      - condition: `self.Vehicle_Variant == '250'`
      - condition: `self.LockValidData == 1`
      - condition: `self.Vehicle_Variant == '250'`
      - condition: `self.Vehicle_Variant == '250'`
      - condition: `self.LockValidData == 1`
      - condition: `self.LockValidData == 1`
      - condition: `self.LockValidData == 1`
      - `MainLibrary.Serial` **_impl_F167**
        - condition: `self.LockValidData == 1`
        - `Standard.LibraryLinkBlock` **Reset** -> `Test Builder.Reset`
          - param `Attributes` (in=True out=False) = `{}`
        - `MetaTemplate.Frame` **Impl1** -> `Test Builder.Step`
          - attr: State=PrototypeInstance
          - param `Attributes` (in=True out=False) = `{}`
          - `MetaTemplate.ActualBlockSlot` **Body**
            - `MainLibrary.Exec` **Exec** **[DISABLED]**
              - python:
                ```python
                del dict
                ```
            - `Report.AddText` **Mapping files Initalization**
            - `MainLibrary.Serial` **Init_Mappings_GlobalVariables**
              - `MainLibrary.Exec` **OutputFenster**
                - python:
                  ```python
                  print " Initialization of Mapping Files started..."
                  
                  
                  ```
              - `Report.AddText` **Initalization of Codings**
              - `MainLibrary.ExecFile` **GlobaleVariablen**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\Global_Variables.py`
              - `MainLibrary.ExecFile` **Funktionen**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\Functions.py`
              - `MainLibrary.ExecFile` **XCP_map**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_XCP_Sys_a2l.py`
              - `MainLibrary.ExecFile` **Proxi_Config**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_Proxi_Config.py`
              - `MainLibrary.ExecFile` **Proxi_Value** **[DISABLED]**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_Proxi_Value.py`
              - `MainLibrary.ExecFile` **P_Parm_Config**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_P_param_Config.py`
              - `MainLibrary.ExecFile` **FIU_Mapping**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\FIU_mapping.py`
              - `MainLibrary.ExecFile` **BCM_Msg_ID**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\BCM_Msg_ID.py`
            - `MainLibrary.Serial` **MAPort**
              - `Report.AddText` **MAPort Initalization**
              - `MainLibrary.Exec` **MAPort**
                - python:
                  ```python
                  print "Initalizing MAPort..."
                  import platform
                  CurrentPC = platform.node()
                  
                  if CurrentPC == "BANI-C-004J0":
                      self.MAPortConfiguration = {u'ApplicationPath': str('P:\Ferrari_F167\Model_Exp_Files_Ferrari\CDNG_Experiment\Project_BCM_Ferrari_F167\Variable Descriptions\BEG_BCM_SCLX_Ferrari_F167.sdf\BEG_BCM_SCLX_Ferrari_F167.sdf'), u'PlatformIdentifier' : u'SCALEXIO'}
                  else:
                      self.MAPortConfiguration = {u'ApplicationPath': str('P:\\Ferrari_F167\\Model_Exp_Files_Ferrari\\CDNG_Experiment\\Project_BCM_Ferrari\Variable Descriptions\\bcm_37w.sdf\\bcm_37w.sdf'), u'PlatformIdentifier' : u'ds1006'}
                  ```
              - `Standard.LibraryLinkBlock` **InitMAPort** -> `XIL API Convenience.InitMAPort`
                - param `MAPortConfiguration` (in=True out=False) = `{u'ApplicationPath': u'', u'PlatformIdentifier': u''}`
                - param `Vendor` (in=True out=False) = `dSPACE`
              - `MainLibrary.Exec` **MAPort1**
                - python:
                  ```python
                  print "MAPort Initalized"
                  ```
            - `MainLibrary.Exec` **CurrentPC** **[DISABLED]**
              - python:
                ```python
                CurrentPC = platform.node()
                ```
            - `MainLibrary.Serial` **Diag_comm** **[DISABLED]**
              - `MainLibrary.Serial` **Serial**
                - `Report.AddText` **Diag comm Initalization**
                - `MainLibrary.Exec` **Diag_System**
                  - python:
                    ```python
                    print "Establishing Diagnostic communication"
                    ```
                - `Standard.LibraryLinkBlock` **Sti_KL30_Reset** -> `Project_Lib_BEG.Sti_KL30_Reset` **[DISABLED]**
                - `RemoteDiagnosticsCOM.SelectProject` **Select Diag_System project**
              - `MainLibrary.Serial` **Serial1**
                - `RemoteDiagnosticsCOM.SelectProject` **XCP_System_Project**
                - `RemoteCalibrationCOM.SelectProject` **SelectProject**
                - `RemoteCalibrationCOM.SwitchOffline` **SwitchOffline**
              - `Standard.LibraryLinkBlock` **StopOnlineCalibration** -> `ControlDesk Access.StopOnlineCalibration`
              - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
                - param `Time` (in=True out=True) = `1`
              - `Standard.LibraryLinkBlock` **StartOnlineCalibration** -> `ControlDesk Access.StartOnlineCalibration`
              - `RemoteCalibrationCOM.SwitchOnline` **SwitchOnline** **[DISABLED]**
            - `MainLibrary.Exec` **Sequence_time**
              - python:
                ```python
                import time
                SequenceStartTime = time.time()
                ```
            - `MainLibrary.Serial` **Init_RTSignals** **[DISABLED]**
            - `MainLibrary.Serial` **Init_Codings** **[DISABLED]**
            - `MainLibrary.Exec` **Initialisierung beendet**
              - python:
                ```python
                #print '\n\n#################################################################'
                #print '\n\tInitialisierung beendet'
                #print '\n#################################################################'
                
                lokaleAnpassung      = {}
                lokaleParametrierung = {}
                ```
        - `MainLibrary.Serial` **Lock_Validity_Signal**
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
            - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
              - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
              - param `Value` (in=True out=False) = `0`
            - `MainLibrary.Exec` **Exec1**
              - python:
                ```python
                print '***Latches unlocked***'
                ```
            - `MainLibrary.Serial` **TrunkClose**
              - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Gangwahl/P_Verriegelt@S_State/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A49_trunk_latch_ajar_switch/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Aussenlicht_Heck/C41_trunk_power_striker_extended_switch/Control/Value`
                - param `Value` (in=True out=False) = `1`
            - `MainLibrary.Exec` **Exec4**
              - python:
                ```python
                print '***Trunk Closed***'
                ```
            - `MainLibrary.Serial` **Lock**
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
                - `Standard.LibraryLinkBlock` **Wait3** -> `BCM Common Library.Wait`
                  - param `Time` (in=True out=True) = `1`
              - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
                - param `Time` (in=True out=True) = `2`
            - `MainLibrary.Exec` **Exec3**
              - python:
                ```python
                print '***Doors locked in order to set lock validity signal to valid***'
                ```
            - `MainLibrary.Serial` **Unlock**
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
              - `Standard.LibraryLinkBlock` **Write5** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `0`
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
        - `MainLibrary.Exec` **OutputFenster**
          - python:
            ```python
            print ""
            print ""
            print "########################################################"
            print "# Initialization Complete..."
            print "########################################################"
            print ""
            print ""
            
            ```
        - `Standard.LibraryLinkBlock` **Proxy_write** -> `Project_Library_F175.Proxy_write`
          - param `Parameter` (in=True out=True) = `Power_Unit`
          - param `Value` (in=True out=True) = `1`
      - `MainLibrary.Serial` **_impl_F250**
        - condition: `self.LockValidData == 1`
        - `Standard.LibraryLinkBlock` **Reset** -> `Test Builder.Reset`
          - param `Attributes` (in=True out=False) = `{}`
        - `MetaTemplate.Frame` **Impl1** -> `Test Builder.Step`
          - attr: State=PrototypeInstance
          - param `Attributes` (in=True out=False) = `{}`
          - `MetaTemplate.ActualBlockSlot` **Body**
            - `MainLibrary.Exec` **Exec** **[DISABLED]**
              - python:
                ```python
                del dict
                ```
            - `Report.AddText` **Mapping files Initalization**
            - `MainLibrary.Serial` **Init_Mappings_GlobalVariables**
              - `MainLibrary.Exec` **OutputFenster**
                - python:
                  ```python
                  print " Initialization of Mapping Files started..."
                  
                  
                  ```
              - `Report.AddText` **Initalization of Codings**
              - `MainLibrary.ExecFile` **GlobaleVariablen**
                - file: `P:\Ferrari_F250\Aud_Work_Folder\HiL_Mapping_Files_Ferrari\Global_Variables.py`
              - `MainLibrary.ExecFile` **Funktionen**
                - file: `P:\Ferrari_F250\Aud_Work_Folder\HiL_Mapping_Files_Ferrari\Functions.py`
              - `MainLibrary.ExecFile` **XCP_map**
                - file: `P:\Ferrari_F250\Aud_Work_Folder\HiL_Mapping_Files_Ferrari\F175_XCP_Sys_a2l.py`
              - `MainLibrary.ExecFile` **Proxi_Config**
                - file: `P:\Ferrari_F250\Aud_Work_Folder\HiL_Mapping_Files_Ferrari\F175_Proxi_Config.py`
              - `MainLibrary.ExecFile` **Proxi_Value** **[DISABLED]**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_Proxi_Value.py`
              - `MainLibrary.ExecFile` **P_Parm_Config**
                - file: `P:\Ferrari_F250\Aud_Work_Folder\HiL_Mapping_Files_Ferrari\F175_P_param_Config.py`
              - `MainLibrary.ExecFile` **FIU_Mapping**
                - file: `P:\Ferrari_F250\Aud_Work_Folder\HiL_Mapping_Files_Ferrari\FIU_mapping.py`
              - `MainLibrary.ExecFile` **BCM_Msg_ID**
                - file: `P:\Ferrari_F250\Aud_Work_Folder\HiL_Mapping_Files_Ferrari\BCM_Msg_ID.py`
            - `MainLibrary.Serial` **MAPort**
              - `Report.AddText` **MAPort Initalization**
              - `MainLibrary.Exec` **MAPort**
                - python:
                  ```python
                  print "Initalizing MAPort..."
                  import platform
                  CurrentPC = platform.node()
                  
                  if CurrentPC == "BANI-C-004J0":
                      self.MAPortConfiguration = {u'ApplicationPath': str('P:\Ferrari_F250\Model_Exp_Files_Ferrari\CDNG_Experiment\Project_BCM_Ferrari_f250_v1\Variable Descriptions\BEG_BCM_SCLX_Ferrari_F250.sdf\BEG_BCM_SCLX_Ferrari_F250.sdf'), u'PlatformIdentifier' : u'SCALEXIO'}
                  else:
                      self.MAPortConfiguration = {u'ApplicationPath': str('P:\Ferrari_F250\Model_Exp_Files_Ferrari\CDNG_Experiment\Project_BCM_Ferrari_f250_v1\Variable Descriptions\BEG_BCM_SCLX_Ferrari_F250.sdf\BEG_BCM_SCLX_Ferrari_F250.sdf'), u'PlatformIdentifier' : u'ds1006'}
                  ```
              - `Standard.LibraryLinkBlock` **InitMAPort** -> `XIL API Convenience.InitMAPort`
                - param `MAPortConfiguration` (in=True out=False) = `{u'ApplicationPath': u'', u'PlatformIdentifier': u''}`
                - param `Vendor` (in=True out=False) = `dSPACE`
              - `MainLibrary.Exec` **MAPort1**
                - python:
                  ```python
                  print "MAPort Initalized"
                  ```
            - `MainLibrary.Exec` **CurrentPC** **[DISABLED]**
              - python:
                ```python
                CurrentPC = platform.node()
                ```
            - `MainLibrary.Serial` **Diag_comm** **[DISABLED]**
              - `MainLibrary.Serial` **Serial**
                - `Report.AddText` **Diag comm Initalization**
                - `MainLibrary.Exec` **Diag_System**
                  - python:
                    ```python
                    print "Establishing Diagnostic communication"
                    ```
                - `Standard.LibraryLinkBlock` **Sti_KL30_Reset** -> `Project_Lib_BEG.Sti_KL30_Reset` **[DISABLED]**
                - `RemoteDiagnosticsCOM.SelectProject` **Select Diag_System project**
              - `MainLibrary.Serial` **Serial1**
                - `RemoteDiagnosticsCOM.SelectProject` **XCP_System_Project**
                - `RemoteCalibrationCOM.SelectProject` **SelectProject**
                - `RemoteCalibrationCOM.SwitchOffline` **SwitchOffline**
              - `Standard.LibraryLinkBlock` **StopOnlineCalibration** -> `ControlDesk Access.StopOnlineCalibration`
              - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
                - param `Time` (in=True out=True) = `1`
              - `Standard.LibraryLinkBlock` **StartOnlineCalibration** -> `ControlDesk Access.StartOnlineCalibration`
              - `RemoteCalibrationCOM.SwitchOnline` **SwitchOnline** **[DISABLED]**
            - `MainLibrary.Exec` **Sequence_time**
              - python:
                ```python
                import time
                SequenceStartTime = time.time()
                ```
            - `MainLibrary.Serial` **Init_RTSignals** **[DISABLED]**
            - `MainLibrary.Serial` **Init_Codings** **[DISABLED]**
            - `MainLibrary.Exec` **Initialisierung beendet**
              - python:
                ```python
                #print '\n\n#################################################################'
                #print '\n\tInitialisierung beendet'
                #print '\n#################################################################'
                
                lokaleAnpassung      = {}
                lokaleParametrierung = {}
                ```
        - `MainLibrary.Serial` **Lock_Validity_Signal**
          - condition: `self.LockValidData == 1`
          - param `LockValidData` (in=True out=True) = `1L`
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
            - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
              - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
              - param `Value` (in=True out=False) = `0`
            - `MainLibrary.Exec` **Exec1**
              - python:
                ```python
                print '***Latches unlocked***'
                ```
            - `MainLibrary.Serial` **TrunkClose** **[DISABLED]**
              - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Gangwahl/P_Verriegelt@S_State/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A49_trunk_latch_ajar_switch/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Aussenlicht_Heck/C41_trunk_power_striker_extended_switch/Control/Value`
                - param `Value` (in=True out=False) = `1`
            - `MainLibrary.Exec` **Exec4**
              - python:
                ```python
                print '***Trunk Closed***'
                ```
            - `MainLibrary.Serial` **Lock**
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
                - `Standard.LibraryLinkBlock` **Wait3** -> `BCM Common Library.Wait`
                  - param `Time` (in=True out=True) = `1`
              - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
                - param `Time` (in=True out=True) = `2`
            - `MainLibrary.Exec` **Exec3**
              - python:
                ```python
                print '***Doors locked in order to set lock validity signal to valid***'
                ```
            - `MainLibrary.Serial` **Unlock**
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
              - `Standard.LibraryLinkBlock` **Write5** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `0`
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
        - `MainLibrary.Exec` **OutputFenster**
          - python:
            ```python
            print ""
            print ""
            print "########################################################"
            print "# Initialization Complete..."
            print "########################################################"
            print ""
            print ""
            
            ```
        - `Standard.LibraryLinkBlock` **Proxy_write** -> `Project_Library_F175.Proxy_write`
          - param `Parameter` (in=True out=True) = `Power_Unit`
          - param `Value` (in=True out=True) = `1`
      - `MainLibrary.Serial` **_impl_F175**
        - condition: `self.LockValidData == 1`
        - `Standard.LibraryLinkBlock` **Reset** -> `Test Builder.Reset`
          - param `Attributes` (in=True out=False) = `{}`
        - `MetaTemplate.Frame` **Impl1** -> `Test Builder.Step`
          - attr: State=PrototypeInstance
          - param `Attributes` (in=True out=False) = `{}`
          - `MetaTemplate.ActualBlockSlot` **Body**
            - `MainLibrary.Exec` **Exec** **[DISABLED]**
              - python:
                ```python
                del dict
                ```
            - `Report.AddText` **Mapping files Initalization**
            - `MainLibrary.Serial` **Init_Mappings_GlobalVariables**
              - `MainLibrary.Exec` **OutputFenster**
                - python:
                  ```python
                  print " Initialization of Mapping Files started..."
                  
                  
                  ```
              - `Report.AddText` **Initalization of Codings**
              - `MainLibrary.ExecFile` **GlobaleVariablen**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\Global_Variables.py`
              - `MainLibrary.ExecFile` **Funktionen**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\Functions.py`
              - `MainLibrary.ExecFile` **XCP_map**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_XCP_Sys_a2l.py`
              - `MainLibrary.ExecFile` **Proxi_Config**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_Proxi_Config.py`
              - `MainLibrary.ExecFile` **Proxi_Value** **[DISABLED]**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_Proxi_Value.py`
              - `MainLibrary.ExecFile` **P_Parm_Config**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_P_param_Config.py`
              - `MainLibrary.ExecFile` **FIU_Mapping**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\FIU_mapping.py`
              - `MainLibrary.ExecFile` **BCM_Msg_ID**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\BCM_Msg_ID.py`
            - `MainLibrary.Serial` **MAPort**
              - `Report.AddText` **MAPort Initalization**
              - `MainLibrary.Exec` **MAPort**
                - python:
                  ```python
                  print "Initalizing MAPort..."
                  import platform
                  CurrentPC = platform.node()
                  
                  if CurrentPC == "BANI-C-004J0":
                      self.MAPortConfiguration = {u'ApplicationPath': str('P:\\Ferrari\\Model_Exp_Files_Ferrari\\CDNG_Experiment\\Project_BCM_Ferrari\\Variable Descriptions\\BEG_BCM_SCLX_Ferrari_F175.sdf\\BEG_BCM_SCLX_Ferrari_F175.sdf'), u'PlatformIdentifier' : u'SCALEXIO'}
                  else:
                      self.MAPortConfiguration = {u'ApplicationPath': str('P:\\Ferrari\Model_Exp_Files_Ferrari\\CDNG_Experiment\\Project_BCM_Ferrari\\Variable Descriptions\\bcm_37w.sdf\\bcm_37w.sdf'), u'PlatformIdentifier' : u'ds1006'}
                  ```
              - `Standard.LibraryLinkBlock` **InitMAPort** -> `XIL API Convenience.InitMAPort`
                - param `MAPortConfiguration` (in=True out=False) = `{u'ApplicationPath': u'', u'PlatformIdentifier': u''}`
                - param `Vendor` (in=True out=False) = `dSPACE`
              - `MainLibrary.Exec` **MAPort1**
                - python:
                  ```python
                  print "MAPort Initalized"
                  ```
            - `MainLibrary.Exec` **CurrentPC** **[DISABLED]**
              - python:
                ```python
                CurrentPC = platform.node()
                ```
            - `MainLibrary.Serial` **Diag_comm** **[DISABLED]**
              - `MainLibrary.Serial` **Serial**
                - `Report.AddText` **Diag comm Initalization**
                - `MainLibrary.Exec` **Diag_System**
                  - python:
                    ```python
                    print "Establishing Diagnostic communication"
                    ```
                - `Standard.LibraryLinkBlock` **Sti_KL30_Reset** -> `Project_Lib_BEG.Sti_KL30_Reset` **[DISABLED]**
                - `RemoteDiagnosticsCOM.SelectProject` **Select Diag_System project**
              - `MainLibrary.Serial` **Serial1**
                - `RemoteDiagnosticsCOM.SelectProject` **XCP_System_Project**
                - `RemoteCalibrationCOM.SelectProject` **SelectProject**
                - `RemoteCalibrationCOM.SwitchOffline` **SwitchOffline**
              - `Standard.LibraryLinkBlock` **StopOnlineCalibration** -> `ControlDesk Access.StopOnlineCalibration`
              - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
                - param `Time` (in=True out=True) = `1`
              - `Standard.LibraryLinkBlock` **StartOnlineCalibration** -> `ControlDesk Access.StartOnlineCalibration`
              - `RemoteCalibrationCOM.SwitchOnline` **SwitchOnline** **[DISABLED]**
            - `MainLibrary.Exec` **Sequence_time**
              - python:
                ```python
                import time
                SequenceStartTime = time.time()
                ```
            - `MainLibrary.Serial` **Init_RTSignals** **[DISABLED]**
            - `MainLibrary.Serial` **Init_Codings** **[DISABLED]**
            - `MainLibrary.Exec` **Initialisierung beendet**
              - python:
                ```python
                #print '\n\n#################################################################'
                #print '\n\tInitialisierung beendet'
                #print '\n#################################################################'
                
                lokaleAnpassung      = {}
                lokaleParametrierung = {}
                ```
        - `MainLibrary.Serial` **Lock_Validity_Signal**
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
            - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
              - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
              - param `Value` (in=True out=False) = `0`
            - `MainLibrary.Exec` **Exec1**
              - python:
                ```python
                print '***Latches unlocked***'
                ```
            - `MainLibrary.Serial` **TrunkClose**
              - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Gangwahl/P_Verriegelt@S_State/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A49_trunk_latch_ajar_switch/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Aussenlicht_Heck/C41_trunk_power_striker_extended_switch/Control/Value`
                - param `Value` (in=True out=False) = `1`
            - `MainLibrary.Exec` **Exec4**
              - python:
                ```python
                print '***Trunk Closed***'
                ```
            - `MainLibrary.Serial` **Lock**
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
              - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
                - param `Time` (in=True out=True) = `2`
            - `MainLibrary.Exec` **Exec3**
              - python:
                ```python
                print '***Doors locked in order to set lock validity signal to valid***'
                ```
            - `MainLibrary.Serial` **Unlock**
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
              - `Standard.LibraryLinkBlock` **Write5** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `0`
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
        - `MainLibrary.Exec` **OutputFenster**
          - python:
            ```python
            print ""
            print ""
            print "########################################################"
            print "# Initialization Complete..."
            print "########################################################"
            print ""
            print ""
            
            ```
        - `Standard.LibraryLinkBlock` **Proxy_write** -> `Project_Library_F175.Proxy_write`
          - param `Parameter` (in=True out=True) = `Power_Unit`
          - param `Value` (in=True out=True) = `1`
  - `MainLibrary.Serial` **Serial1** **[DISABLED]**
    - condition: `self.Vehicle_Variant == '167'`
    - condition: `self.LockValidData == 1`
    - condition: `self.LockValidData == 1`
    - param `SWVersion` (in=True out=True) = `175_C0.9.9`
    - param `Vehicle_Variant` (in=True out=True) = `175`
    - `MainLibrary.Serial` **SW_Version**
      - `MainLibrary.Serial` **Serial**
        - param `ResultData` (in=True out=True) = `{}`
        - param `SW_Version` (in=True out=True) = `167_C0.1.1`
        - param `List` (in=True out=True) = `['175_C0.9.9 V005']`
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
    - `MainLibrary.IfThenElse` **IfThenElse**
      - condition: `self.Vehicle_Variant == '167'`
      - condition: `self.LockValidData == 1`
      - condition: `self.Vehicle_Variant == '167'`
      - condition: `self.Vehicle_Variant == '167'`
      - condition: `self.LockValidData == 1`
      - condition: `self.LockValidData == 1`
      - condition: `self.LockValidData == 1`
      - `MainLibrary.Serial` **_impl_F167**
        - condition: `self.LockValidData == 1`
        - `Standard.LibraryLinkBlock` **Reset** -> `Test Builder.Reset`
          - param `Attributes` (in=True out=False) = `{}`
        - `MetaTemplate.Frame` **Impl1** -> `Test Builder.Step`
          - attr: State=PrototypeInstance
          - param `Attributes` (in=True out=False) = `{}`
          - `MetaTemplate.ActualBlockSlot` **Body**
            - `MainLibrary.Exec` **Exec** **[DISABLED]**
              - python:
                ```python
                del dict
                ```
            - `Report.AddText` **Mapping files Initalization**
            - `MainLibrary.Serial` **Init_Mappings_GlobalVariables**
              - `MainLibrary.Exec` **OutputFenster**
                - python:
                  ```python
                  print " Initialization of Mapping Files started..."
                  
                  
                  ```
              - `Report.AddText` **Initalization of Codings**
              - `MainLibrary.ExecFile` **GlobaleVariablen**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\Global_Variables.py`
              - `MainLibrary.ExecFile` **Funktionen**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\Functions.py`
              - `MainLibrary.ExecFile` **XCP_map**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_XCP_Sys_a2l.py`
              - `MainLibrary.ExecFile` **Proxi_Config**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_Proxi_Config.py`
              - `MainLibrary.ExecFile` **Proxi_Value** **[DISABLED]**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_Proxi_Value.py`
              - `MainLibrary.ExecFile` **P_Parm_Config**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_P_param_Config.py`
              - `MainLibrary.ExecFile` **FIU_Mapping**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\FIU_mapping.py`
              - `MainLibrary.ExecFile` **BCM_Msg_ID**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\BCM_Msg_ID.py`
            - `MainLibrary.Serial` **MAPort**
              - `Report.AddText` **MAPort Initalization**
              - `MainLibrary.Exec` **MAPort**
                - python:
                  ```python
                  print "Initalizing MAPort..."
                  import platform
                  CurrentPC = platform.node()
                  
                  if CurrentPC == "BANI-C-004J0":
                      self.MAPortConfiguration = {u'ApplicationPath': str('P:\Ferrari_F167\Model_Exp_Files_Ferrari\CDNG_Experiment\Project_BCM_Ferrari_F167\Variable Descriptions\BEG_BCM_SCLX_Ferrari_F167.sdf\BEG_BCM_SCLX_Ferrari_F167.sdf'), u'PlatformIdentifier' : u'SCALEXIO'}
                  else:
                      self.MAPortConfiguration = {u'ApplicationPath': str('P:\\Ferrari\\Model_Exp_Files_Ferrari\\CDNG_Experiment\\Project_BCM_Ferrari\\Variable Descriptions\\bcm_37w.sdf\\bcm_37w.sdf'), u'PlatformIdentifier' : u'ds1006'}
                  ```
              - `Standard.LibraryLinkBlock` **InitMAPort** -> `XIL API Convenience.InitMAPort`
                - param `MAPortConfiguration` (in=True out=False) = `{u'ApplicationPath': u'', u'PlatformIdentifier': u''}`
                - param `Vendor` (in=True out=False) = `dSPACE`
              - `MainLibrary.Exec` **MAPort1**
                - python:
                  ```python
                  print "MAPort Initalized"
                  ```
            - `MainLibrary.Exec` **CurrentPC** **[DISABLED]**
              - python:
                ```python
                CurrentPC = platform.node()
                ```
            - `MainLibrary.Serial` **Diag_comm** **[DISABLED]**
              - `MainLibrary.Serial` **Serial**
                - `Report.AddText` **Diag comm Initalization**
                - `MainLibrary.Exec` **Diag_System**
                  - python:
                    ```python
                    print "Establishing Diagnostic communication"
                    ```
                - `Standard.LibraryLinkBlock` **Sti_KL30_Reset** -> `Project_Lib_BEG.Sti_KL30_Reset` **[DISABLED]**
                - `RemoteDiagnosticsCOM.SelectProject` **Select Diag_System project**
              - `MainLibrary.Serial` **Serial1**
                - `RemoteDiagnosticsCOM.SelectProject` **XCP_System_Project**
                - `RemoteCalibrationCOM.SelectProject` **SelectProject**
                - `RemoteCalibrationCOM.SwitchOffline` **SwitchOffline**
              - `Standard.LibraryLinkBlock` **StopOnlineCalibration** -> `ControlDesk Access.StopOnlineCalibration`
              - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
                - param `Time` (in=True out=True) = `1`
              - `Standard.LibraryLinkBlock` **StartOnlineCalibration** -> `ControlDesk Access.StartOnlineCalibration`
              - `RemoteCalibrationCOM.SwitchOnline` **SwitchOnline** **[DISABLED]**
            - `MainLibrary.Exec` **Sequence_time**
              - python:
                ```python
                import time
                SequenceStartTime = time.time()
                ```
            - `MainLibrary.Serial` **Init_RTSignals** **[DISABLED]**
            - `MainLibrary.Serial` **Init_Codings** **[DISABLED]**
            - `MainLibrary.Exec` **Initialisierung beendet**
              - python:
                ```python
                #print '\n\n#################################################################'
                #print '\n\tInitialisierung beendet'
                #print '\n#################################################################'
                
                lokaleAnpassung      = {}
                lokaleParametrierung = {}
                ```
        - `MainLibrary.Serial` **Lock_Validity_Signal**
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
            - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
              - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
              - param `Value` (in=True out=False) = `0`
            - `MainLibrary.Exec` **Exec1**
              - python:
                ```python
                print '***Latches unlocked***'
                ```
            - `MainLibrary.Serial` **TrunkClose**
              - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Gangwahl/P_Verriegelt@S_State/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A49_trunk_latch_ajar_switch/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Aussenlicht_Heck/C41_trunk_power_striker_extended_switch/Control/Value`
                - param `Value` (in=True out=False) = `1`
            - `MainLibrary.Exec` **Exec4**
              - python:
                ```python
                print '***Trunk Closed***'
                ```
            - `MainLibrary.Serial` **Lock**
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
              - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
                - param `Time` (in=True out=True) = `2`
            - `MainLibrary.Serial` **Lock1**
              - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `25`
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
              - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
                - param `Time` (in=True out=True) = `2`
            - `MainLibrary.Exec` **Exec3**
              - python:
                ```python
                print '***Doors locked in order to set lock validity signal to valid***'
                ```
            - `MainLibrary.Serial` **Unlock**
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
              - `Standard.LibraryLinkBlock` **Write5** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `0`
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
        - `MainLibrary.Exec` **OutputFenster**
          - python:
            ```python
            print ""
            print ""
            print "########################################################"
            print "# Initialization Complete..."
            print "########################################################"
            print ""
            print ""
            
            ```
        - `Standard.LibraryLinkBlock` **Proxy_write** -> `Project_Library_F175.Proxy_write`
          - param `Parameter` (in=True out=True) = `Power_Unit`
          - param `Value` (in=True out=True) = `1`
      - `MainLibrary.Serial` **_impl_F175**
        - condition: `self.LockValidData == 1`
        - `Standard.LibraryLinkBlock` **Reset** -> `Test Builder.Reset`
          - param `Attributes` (in=True out=False) = `{}`
        - `MetaTemplate.Frame` **Impl1** -> `Test Builder.Step`
          - attr: State=PrototypeInstance
          - param `Attributes` (in=True out=False) = `{}`
          - `MetaTemplate.ActualBlockSlot` **Body**
            - `MainLibrary.Exec` **Exec** **[DISABLED]**
              - python:
                ```python
                del dict
                ```
            - `Report.AddText` **Mapping files Initalization**
            - `MainLibrary.Serial` **Init_Mappings_GlobalVariables**
              - `MainLibrary.Exec` **OutputFenster**
                - python:
                  ```python
                  print " Initialization of Mapping Files started..."
                  
                  
                  ```
              - `Report.AddText` **Initalization of Codings**
              - `MainLibrary.ExecFile` **GlobaleVariablen**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\Global_Variables.py`
              - `MainLibrary.ExecFile` **Funktionen**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\Functions.py`
              - `MainLibrary.ExecFile` **XCP_map**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_XCP_Sys_a2l.py`
              - `MainLibrary.ExecFile` **Proxi_Config**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_Proxi_Config.py`
              - `MainLibrary.ExecFile` **Proxi_Value** **[DISABLED]**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_Proxi_Value.py`
              - `MainLibrary.ExecFile` **P_Parm_Config**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_P_param_Config.py`
              - `MainLibrary.ExecFile` **FIU_Mapping**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\FIU_mapping.py`
              - `MainLibrary.ExecFile` **BCM_Msg_ID**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\BCM_Msg_ID.py`
            - `MainLibrary.Serial` **MAPort**
              - `Report.AddText` **MAPort Initalization**
              - `MainLibrary.Exec` **MAPort**
                - python:
                  ```python
                  print "Initalizing MAPort..."
                  import platform
                  CurrentPC = platform.node()
                  
                  if CurrentPC == "BANI-C-004J0":
                      self.MAPortConfiguration = {u'ApplicationPath': str('P:\\Ferrari\\Model_Exp_Files_Ferrari\\CDNG_Experiment\\Project_BCM_Ferrari\\Variable Descriptions\\BEG_BCM_SCLX_Ferrari_F175.sdf\\BEG_BCM_SCLX_Ferrari_F175.sdf'), u'PlatformIdentifier' : u'SCALEXIO'}
                  else:
                      self.MAPortConfiguration = {u'ApplicationPath': str('P:\Ferrari\Model_Exp_Files_Ferrari\CDNG_Experiment\Project_BCM_Ferrari\Variable Descriptions\BEG_BCM_SCLX_Ferrari_F175.sdf\BEG_BCM_SCLX_Ferrari_F175.sdf'), u'PlatformIdentifier' : u'ds1006'}
                  ```
              - `Standard.LibraryLinkBlock` **InitMAPort** -> `XIL API Convenience.InitMAPort`
                - param `MAPortConfiguration` (in=True out=False) = `{u'ApplicationPath': u'', u'PlatformIdentifier': u''}`
                - param `Vendor` (in=True out=False) = `dSPACE`
              - `MainLibrary.Exec` **MAPort1**
                - python:
                  ```python
                  print "MAPort Initalized"
                  ```
            - `MainLibrary.Exec` **CurrentPC** **[DISABLED]**
              - python:
                ```python
                CurrentPC = platform.node()
                ```
            - `MainLibrary.Serial` **Diag_comm** **[DISABLED]**
              - `MainLibrary.Serial` **Serial**
                - `Report.AddText` **Diag comm Initalization**
                - `MainLibrary.Exec` **Diag_System**
                  - python:
                    ```python
                    print "Establishing Diagnostic communication"
                    ```
                - `Standard.LibraryLinkBlock` **Sti_KL30_Reset** -> `Project_Lib_BEG.Sti_KL30_Reset` **[DISABLED]**
                - `RemoteDiagnosticsCOM.SelectProject` **Select Diag_System project**
              - `MainLibrary.Serial` **Serial1**
                - `RemoteDiagnosticsCOM.SelectProject` **XCP_System_Project**
                - `RemoteCalibrationCOM.SelectProject` **SelectProject**
                - `RemoteCalibrationCOM.SwitchOffline` **SwitchOffline**
              - `Standard.LibraryLinkBlock` **StopOnlineCalibration** -> `ControlDesk Access.StopOnlineCalibration`
              - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
                - param `Time` (in=True out=True) = `1`
              - `Standard.LibraryLinkBlock` **StartOnlineCalibration** -> `ControlDesk Access.StartOnlineCalibration`
              - `RemoteCalibrationCOM.SwitchOnline` **SwitchOnline** **[DISABLED]**
            - `MainLibrary.Exec` **Sequence_time**
              - python:
                ```python
                import time
                SequenceStartTime = time.time()
                ```
            - `MainLibrary.Serial` **Init_RTSignals** **[DISABLED]**
            - `MainLibrary.Serial` **Init_Codings** **[DISABLED]**
            - `MainLibrary.Exec` **Initialisierung beendet**
              - python:
                ```python
                #print '\n\n#################################################################'
                #print '\n\tInitialisierung beendet'
                #print '\n#################################################################'
                
                lokaleAnpassung      = {}
                lokaleParametrierung = {}
                ```
        - `MainLibrary.Serial` **Lock_Validity_Signal**
          - condition: `self.LockValidData == 1`
          - param `LockValidData` (in=True out=True) = `1L`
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
            - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
              - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
              - param `Value` (in=True out=False) = `0`
            - `MainLibrary.Exec` **Exec1**
              - python:
                ```python
                print '***Latches unlocked***'
                ```
            - `MainLibrary.Serial` **TrunkClose**
              - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Gangwahl/P_Verriegelt@S_State/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A49_trunk_latch_ajar_switch/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Aussenlicht_Heck/C41_trunk_power_striker_extended_switch/Control/Value`
                - param `Value` (in=True out=False) = `1`
            - `MainLibrary.Exec` **Exec4**
              - python:
                ```python
                print '***Trunk Closed***'
                ```
            - `MainLibrary.Serial` **Lock**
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
              - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
                - param `Time` (in=True out=True) = `2`
            - `MainLibrary.Serial` **Lock1**
              - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `25`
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
              - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
                - param `Time` (in=True out=True) = `2`
            - `MainLibrary.Exec` **Exec3**
              - python:
                ```python
                print '***Doors locked in order to set lock validity signal to valid***'
                ```
            - `MainLibrary.Serial` **Unlock**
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
              - `Standard.LibraryLinkBlock` **Write5** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `0`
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
        - `MainLibrary.Exec` **OutputFenster**
          - python:
            ```python
            print ""
            print ""
            print "########################################################"
            print "# Initialization Complete..."
            print "########################################################"
            print ""
            print ""
            
            ```
        - `Standard.LibraryLinkBlock` **Proxy_write** -> `Project_Library_F175.Proxy_write`
          - param `Parameter` (in=True out=True) = `Power_Unit`
          - param `Value` (in=True out=True) = `1`
  - `MainLibrary.Serial` **Serial**
    - condition: `self.Vehicle_Variant == '167'`
    - condition: `self.LockValidData == 1`
    - condition: `self.Vehicle_Variant == '250'`
    - condition: `self.LockValidData == 1`
    - condition: `self.Vehicle_Variant == '169M'`
    - condition: `self.LockValidData == 1`
    - condition: `self.LockValidData == 1`
    - param `SWVersion` (in=True out=True) = `250_C0.1.2`
    - param `Vehicle_Variant` (in=True out=True) = `250`
    - `MainLibrary.Serial` **SW_Version**
      - `MainLibrary.Serial` **Serial**
        - param `SW_Version` (in=True out=True) = `167_C0.1.1`
        - param `List` (in=True out=True) = `['250_C0.1.2 V001']`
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
    - `MainLibrary.IfThenElse` **IfThenElse**
      - condition: `self.Vehicle_Variant == '167'`
      - condition: `self.LockValidData == 1`
      - condition: `self.Vehicle_Variant == '167'`
      - condition: `self.Vehicle_Variant == '167'`
      - condition: `self.LockValidData == 1`
      - condition: `self.Vehicle_Variant == '250'`
      - condition: `self.LockValidData == 1`
      - condition: `self.Vehicle_Variant == '169M'`
      - condition: `self.LockValidData == 1`
      - condition: `self.LockValidData == 1`
      - condition: `self.Vehicle_Variant == '250'`
      - condition: `self.LockValidData == 1`
      - condition: `self.Vehicle_Variant == '169M'`
      - condition: `self.LockValidData == 1`
      - condition: `self.LockValidData == 1`
      - `MainLibrary.Serial` **_impl_F167**
        - condition: `self.LockValidData == 1`
        - `Standard.LibraryLinkBlock` **Reset** -> `Test Builder.Reset`
          - param `Attributes` (in=True out=False) = `{}`
        - `MetaTemplate.Frame` **Impl1** -> `Test Builder.Step`
          - attr: State=PrototypeInstance
          - param `Attributes` (in=True out=False) = `{}`
          - `MetaTemplate.ActualBlockSlot` **Body**
            - `MainLibrary.Exec` **Exec** **[DISABLED]**
              - python:
                ```python
                del dict
                ```
            - `Report.AddText` **Mapping files Initalization**
            - `MainLibrary.Serial` **Init_Mappings_GlobalVariables**
              - `MainLibrary.Exec` **OutputFenster**
                - python:
                  ```python
                  print " Initialization of Mapping Files started..."
                  
                  
                  ```
              - `Report.AddText` **Initalization of Codings**
              - `MainLibrary.ExecFile` **GlobaleVariablen**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\Global_Variables.py`
              - `MainLibrary.ExecFile` **Funktionen**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\Functions.py`
              - `MainLibrary.ExecFile` **XCP_map**
                - file: `P:\Ferrari_F167\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_XCP_Sys_a2l.py`
              - `MainLibrary.ExecFile` **Proxi_Config**
                - file: `P:\Ferrari_F167\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_Proxi_Config.py`
              - `MainLibrary.ExecFile` **Proxi_Value** **[DISABLED]**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_Proxi_Value.py`
              - `MainLibrary.ExecFile` **P_Parm_Config**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_P_param_Config.py`
              - `MainLibrary.ExecFile` **FIU_Mapping**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\FIU_mapping.py`
              - `MainLibrary.ExecFile` **BCM_Msg_ID**
                - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\BCM_Msg_ID.py`
            - `MainLibrary.Serial` **MAPort**
              - `Report.AddText` **MAPort Initalization**
              - `MainLibrary.Exec` **MAPort**
                - python:
                  ```python
                  print "Initalizing MAPort..."
                  import platform
                  CurrentPC = platform.node()
                  
                  if CurrentPC == "BANI-C-004J0":
                      self.MAPortConfiguration = {u'ApplicationPath': str('P:\Ferrari_F167\Model_Exp_Files_Ferrari\CDNG_Experiment\Project_BCM_Ferrari_F167\Variable Descriptions\BEG_BCM_SCLX_Ferrari_F167.sdf\BEG_BCM_SCLX_Ferrari_F167.sdf'), u'PlatformIdentifier' : u'SCALEXIO'}
                  else:
                      self.MAPortConfiguration = {u'ApplicationPath': str('P:\\Ferrari_F167\\Model_Exp_Files_Ferrari\\CDNG_Experiment\\Project_BCM_Ferrari\Variable Descriptions\\bcm_37w.sdf\\bcm_37w.sdf'), u'PlatformIdentifier' : u'ds1006'}
                  ```
              - `Standard.LibraryLinkBlock` **InitMAPort** -> `XIL API Convenience.InitMAPort`
                - param `MAPortConfiguration` (in=True out=False) = `{u'ApplicationPath': u'', u'PlatformIdentifier': u''}`
                - param `Vendor` (in=True out=False) = `dSPACE`
              - `MainLibrary.Exec` **MAPort1**
                - python:
                  ```python
                  print "MAPort Initalized"
                  ```
            - `MainLibrary.Exec` **CurrentPC** **[DISABLED]**
              - python:
                ```python
                CurrentPC = platform.node()
                ```
            - `MainLibrary.Serial` **Diag_comm** **[DISABLED]**
              - `MainLibrary.Serial` **Serial**
                - `Report.AddText` **Diag comm Initalization**
                - `MainLibrary.Exec` **Diag_System**
                  - python:
                    ```python
                    print "Establishing Diagnostic communication"
                    ```
                - `Standard.LibraryLinkBlock` **Sti_KL30_Reset** -> `Project_Lib_BEG.Sti_KL30_Reset` **[DISABLED]**
                - `RemoteDiagnosticsCOM.SelectProject` **Select Diag_System project**
              - `MainLibrary.Serial` **Serial1**
                - `RemoteDiagnosticsCOM.SelectProject` **XCP_System_Project**
                - `RemoteCalibrationCOM.SelectProject` **SelectProject**
                - `RemoteCalibrationCOM.SwitchOffline` **SwitchOffline**
              - `Standard.LibraryLinkBlock` **StopOnlineCalibration** -> `ControlDesk Access.StopOnlineCalibration`
              - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
                - param `Time` (in=True out=True) = `1`
              - `Standard.LibraryLinkBlock` **StartOnlineCalibration** -> `ControlDesk Access.StartOnlineCalibration`
              - `RemoteCalibrationCOM.SwitchOnline` **SwitchOnline** **[DISABLED]**
            - `MainLibrary.Exec` **Sequence_time**
              - python:
                ```python
                import time
                SequenceStartTime = time.time()
                ```
            - `MainLibrary.Serial` **Init_RTSignals** **[DISABLED]**
            - `MainLibrary.Serial` **Init_Codings** **[DISABLED]**
            - `MainLibrary.Exec` **Initialisierung beendet**
              - python:
                ```python
                #print '\n\n#################################################################'
                #print '\n\tInitialisierung beendet'
                #print '\n#################################################################'
                
                lokaleAnpassung      = {}
                lokaleParametrierung = {}
                ```
        - `MainLibrary.Serial` **Lock_Validity_Signal**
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
            - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
              - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
              - param `Value` (in=True out=False) = `0`
            - `MainLibrary.Exec` **Exec1**
              - python:
                ```python
                print '***Latches unlocked***'
                ```
            - `MainLibrary.Serial` **TrunkClose**
              - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Gangwahl/P_Verriegelt@S_State/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A49_trunk_latch_ajar_switch/Control/Value`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Aussenlicht_Heck/C41_trunk_power_striker_extended_switch/Control/Value`
                - param `Value` (in=True out=False) = `1`
            - `MainLibrary.Exec` **Exec4**
              - python:
                ```python
                print '***Trunk Closed***'
                ```
            - `MainLibrary.Serial` **Lock**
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
                - `Standard.LibraryLinkBlock` **Wait3** -> `BCM Common Library.Wait`
                  - param `Time` (in=True out=True) = `1`
              - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `0`
              - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
                - param `Time` (in=True out=True) = `2`
            - `MainLibrary.Exec` **Exec3**
              - python:
                ```python
                print '***Doors locked in order to set lock validity signal to valid***'
                ```
            - `MainLibrary.Serial` **Unlock**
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
              - `Standard.LibraryLinkBlock` **Write5** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `0`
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
        - `MainLibrary.Exec` **OutputFenster**
          - python:
            ```python
            print ""
            print ""
            print "########################################################"
            print "# Initialization Complete..."
            print "########################################################"
            print ""
            print ""
            
            ```
        - `Standard.LibraryLinkBlock` **Proxy_write** -> `Project_Library_F175.Proxy_write`
          - param `Parameter` (in=True out=True) = `Power_Unit`
          - param `Value` (in=True out=True) = `1`
      - `MainLibrary.IfThenElse` **IfThenElse**
        - condition: `self.Vehicle_Variant == '250'`
        - condition: `self.LockValidData == 1`
        - condition: `self.Vehicle_Variant == '250'`
        - condition: `self.Vehicle_Variant == '250'`
        - condition: `self.LockValidData == 1`
        - condition: `self.Vehicle_Variant == '169M'`
        - condition: `self.LockValidData == 1`
        - condition: `self.LockValidData == 1`
        - condition: `self.Vehicle_Variant == '169M'`
        - condition: `self.LockValidData == 1`
        - condition: `self.LockValidData == 1`
        - `MainLibrary.Serial` **_impl_F250**
          - condition: `self.LockValidData == 1`
          - `Standard.LibraryLinkBlock` **Reset** -> `Test Builder.Reset`
            - param `Attributes` (in=True out=False) = `{}`
          - `MetaTemplate.Frame` **Impl1** -> `Test Builder.Step`
            - attr: State=PrototypeInstance
            - param `Attributes` (in=True out=False) = `{}`
            - `MetaTemplate.ActualBlockSlot` **Body**
              - `MainLibrary.Exec` **Exec** **[DISABLED]**
                - python:
                  ```python
                  del dict
                  ```
              - `Report.AddText` **Mapping files Initalization**
              - `MainLibrary.Serial` **Init_Mappings_GlobalVariables1**
                - `MainLibrary.Exec` **OutputFenster**
                  - python:
                    ```python
                    print " Initialization of Mapping Files started..."
                    
                    
                    ```
                - `Report.AddText` **Initalization of Codings**
                - `MainLibrary.ExecFile` **GlobaleVariablen**
                  - file: `P:\Ferrari_F250\Aud_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\Global_Variables.py`
                - `MainLibrary.ExecFile` **Funktionen**
                  - file: `P:\Ferrari_F250\Aud_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\Functions.py`
                - `MainLibrary.ExecFile` **XCP_map**
                  - file: `P:\Ferrari_F250\Aud_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_XCP_Sys_a2l.py`
                - `MainLibrary.ExecFile` **Proxi_Config**
                  - file: `P:\Ferrari_F250\Aud_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_Proxi_Config.py`
                - `MainLibrary.ExecFile` **Proxi_Value** **[DISABLED]**
                  - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_Proxi_Value.py`
                - `MainLibrary.ExecFile` **P_Parm_Config**
                  - file: `P:\Ferrari_F250\Aud_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_P_param_Config.py`
                - `MainLibrary.ExecFile` **FIU_Mapping**
                  - file: `P:\Ferrari_F250\Aud_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\FIU_mapping.py`
                - `MainLibrary.ExecFile` **BCM_Msg_ID**
                  - file: `P:\Ferrari_F250\Aud_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\BCM_Msg_ID.py`
              - `MainLibrary.Serial` **MAPort**
                - `Report.AddText` **MAPort Initalization**
                - `MainLibrary.Exec` **MAPort**
                  - python:
                    ```python
                    print "Initalizing MAPort..."
                    import platform
                    CurrentPC = platform.node()
                    
                    if CurrentPC == "BANI-C-004J0":
                        self.MAPortConfiguration = {u'ApplicationPath': str('P:\Ferrari_F250\Model_Exp_Files_Ferrari\CDNG_Experiment\Project_BCM_Ferrari_F250\Variable Descriptions\BEG_BCM_SCLX_Ferrari_F250.sdf\BEG_BCM_SCLX_Ferrari_F250.sdf'), u'PlatformIdentifier' : u'SCALEXIO'}
                    else:
                        self.MAPortConfiguration = {u'ApplicationPath': str('P:\Ferrari_F250\Model_Exp_Files_Ferrari\CDNG_Experiment\Project_BCM_Ferrari_F250\Variable Descriptions\BEG_BCM_SCLX_Ferrari_F250.sdf\BEG_BCM_SCLX_Ferrari_F250.sdf'), u'PlatformIdentifier' : u'ds1006'}
                    ```
                - `Standard.LibraryLinkBlock` **InitMAPort** -> `XIL API Convenience.InitMAPort`
                  - param `MAPortConfiguration` (in=True out=False) = `{u'ApplicationPath': u'', u'PlatformIdentifier': u''}`
                  - param `Vendor` (in=True out=False) = `dSPACE`
                - `MainLibrary.Exec` **MAPort1**
                  - python:
                    ```python
                    print "MAPort Initalized"
                    ```
              - `MainLibrary.Exec` **CurrentPC** **[DISABLED]**
                - python:
                  ```python
                  CurrentPC = platform.node()
                  ```
              - `MainLibrary.Serial` **Diag_comm** **[DISABLED]**
                - `MainLibrary.Serial` **Serial**
                  - `Report.AddText` **Diag comm Initalization**
                  - `MainLibrary.Exec` **Diag_System**
                    - python:
                      ```python
                      print "Establishing Diagnostic communication"
                      ```
                  - `Standard.LibraryLinkBlock` **Sti_KL30_Reset** -> `Project_Lib_BEG.Sti_KL30_Reset` **[DISABLED]**
                  - `RemoteDiagnosticsCOM.SelectProject` **Select Diag_System project**
                - `MainLibrary.Serial` **Serial1**
                  - `RemoteDiagnosticsCOM.SelectProject` **XCP_System_Project**
                  - `RemoteCalibrationCOM.SelectProject` **SelectProject**
                  - `RemoteCalibrationCOM.SwitchOffline` **SwitchOffline**
                - `Standard.LibraryLinkBlock` **StopOnlineCalibration** -> `ControlDesk Access.StopOnlineCalibration`
                - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
                  - param `Time` (in=True out=True) = `1`
                - `Standard.LibraryLinkBlock` **StartOnlineCalibration** -> `ControlDesk Access.StartOnlineCalibration`
                - `RemoteCalibrationCOM.SwitchOnline` **SwitchOnline** **[DISABLED]**
              - `MainLibrary.Exec` **Sequence_time**
                - python:
                  ```python
                  import time
                  SequenceStartTime = time.time()
                  ```
              - `MainLibrary.Serial` **Init_RTSignals** **[DISABLED]**
              - `MainLibrary.Serial` **Init_Codings** **[DISABLED]**
              - `MainLibrary.Exec` **Initialisierung beendet**
                - python:
                  ```python
                  #print '\n\n#################################################################'
                  #print '\n\tInitialisierung beendet'
                  #print '\n#################################################################'
                  
                  lokaleAnpassung      = {}
                  lokaleParametrierung = {}
                  ```
          - `MainLibrary.Serial` **Lock_Validity_Signal**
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
              - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                - param `Value` (in=True out=False) = `0`
              - `MainLibrary.Exec` **Exec1**
                - python:
                  ```python
                  print '***Latches unlocked***'
                  ```
              - `MainLibrary.Serial` **TrunkClose**
                - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Gangwahl/P_Verriegelt@S_State/Control/Value`
                  - param `Value` (in=True out=False) = `0`
                - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A49_trunk_latch_ajar_switch/Control/Value`
                  - param `Value` (in=True out=False) = `0`
                - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Aussenlicht_Heck/C41_trunk_power_striker_extended_switch/Control/Value`
                  - param `Value` (in=True out=False) = `1`
              - `MainLibrary.Exec` **Exec4**
                - python:
                  ```python
                  print '***Trunk Closed***'
                  ```
              - `MainLibrary.Serial` **Lock**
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
                  - `Standard.LibraryLinkBlock` **Wait3** -> `BCM Common Library.Wait`
                    - param `Time` (in=True out=True) = `1`
                - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                  - param `Value` (in=True out=False) = `0`
                - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
                  - param `Time` (in=True out=True) = `2`
              - `MainLibrary.Exec` **Exec3**
                - python:
                  ```python
                  print '***Doors locked in order to set lock validity signal to valid***'
                  ```
              - `MainLibrary.Serial` **Unlock**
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
                - `Standard.LibraryLinkBlock` **Write5** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                  - param `Value` (in=True out=False) = `0`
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
          - `MainLibrary.Exec` **OutputFenster**
            - python:
              ```python
              print ""
              print ""
              print "########################################################"
              print "# Initialization Complete..."
              print "########################################################"
              print ""
              print ""
              
              ```
          - `Standard.LibraryLinkBlock` **Proxy_write** -> `Project_Library_F175.Proxy_write`
            - param `Parameter` (in=True out=True) = `Power_Unit`
            - param `Value` (in=True out=True) = `1`
        - `MainLibrary.IfThenElse` **IfThenElse**
          - condition: `self.Vehicle_Variant == '169M'`
          - condition: `self.LockValidData == 1`
          - condition: `self.Vehicle_Variant == '169M'`
          - condition: `self.Vehicle_Variant == '169M'`
          - condition: `self.LockValidData == 1`
          - condition: `self.LockValidData == 1`
          - condition: `self.LockValidData == 1`
          - `MainLibrary.Serial` **_impl_F169M**
            - condition: `self.LockValidData == 1`
            - `Standard.LibraryLinkBlock` **Reset** -> `Test Builder.Reset`
              - param `Attributes` (in=True out=False) = `{}`
            - `MetaTemplate.Frame` **Impl1** -> `Test Builder.Step`
              - attr: State=PrototypeInstance
              - param `Attributes` (in=True out=False) = `{}`
              - `MetaTemplate.ActualBlockSlot` **Body**
                - `MainLibrary.Exec` **Exec** **[DISABLED]**
                  - python:
                    ```python
                    del dict
                    ```
                - `Report.AddText` **Mapping files Initalization**
                - `MainLibrary.Serial` **Init_Mappings_GlobalVariables**
                  - `MainLibrary.Exec` **OutputFenster**
                    - python:
                      ```python
                      print " Initialization of Mapping Files started..."
                      
                      
                      ```
                  - `Report.AddText` **Initalization of Codings**
                  - `MainLibrary.ExecFile` **GlobaleVariablen**
                    - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\Global_Variables.py`
                  - `MainLibrary.ExecFile` **Funktionen**
                    - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\Functions.py`
                  - `MainLibrary.ExecFile` **XCP_map**
                    - file: `P:\Ferrari_F167\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_XCP_Sys_a2l.py`
                  - `MainLibrary.ExecFile` **Proxi_Config**
                    - file: `P:\Ferrari_F167\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_Proxi_Config.py`
                  - `MainLibrary.ExecFile` **Proxi_Value** **[DISABLED]**
                    - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_Proxi_Value.py`
                  - `MainLibrary.ExecFile` **P_Parm_Config**
                    - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_P_param_Config.py`
                  - `MainLibrary.ExecFile` **FIU_Mapping**
                    - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\FIU_mapping.py`
                  - `MainLibrary.ExecFile` **BCM_Msg_ID**
                    - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\BCM_Msg_ID.py`
                - `MainLibrary.Serial` **MAPort**
                  - `Report.AddText` **MAPort Initalization**
                  - `MainLibrary.Exec` **MAPort**
                    - python:
                      ```python
                      print "Initalizing MAPort..."
                      import platform
                      CurrentPC = platform.node()
                      
                      if CurrentPC == "BANI-C-004J0":
                          self.MAPortConfiguration = {u'ApplicationPath': str('P:\Ferrari_F169M\Model_Exp_Files_Ferrari\CDNG_Experiment\Project_BCM_Ferrari_F169M\Variable Descriptions\BEG_BCM_SCLX_Ferrari_F169M.sdf\BEG_BCM_SCLX_Ferrari_F169M.sdf'), u'PlatformIdentifier' : u'SCALEXIO'}
                      else:
                          self.MAPortConfiguration = {u'ApplicationPath': str('P:\\Ferrari_F167\\Model_Exp_Files_Ferrari\\CDNG_Experiment\\Project_BCM_Ferrari\Variable Descriptions\\bcm_37w.sdf\\bcm_37w.sdf'), u'PlatformIdentifier' : u'ds1006'}
                      ```
                  - `Standard.LibraryLinkBlock` **InitMAPort** -> `XIL API Convenience.InitMAPort`
                    - param `MAPortConfiguration` (in=True out=False) = `{u'ApplicationPath': u'', u'PlatformIdentifier': u''}`
                    - param `Vendor` (in=True out=False) = `dSPACE`
                  - `MainLibrary.Exec` **MAPort1**
                    - python:
                      ```python
                      print "MAPort Initalized"
                      ```
                - `MainLibrary.Exec` **CurrentPC** **[DISABLED]**
                  - python:
                    ```python
                    CurrentPC = platform.node()
                    ```
                - `MainLibrary.Serial` **Diag_comm** **[DISABLED]**
                  - `MainLibrary.Serial` **Serial**
                    - `Report.AddText` **Diag comm Initalization**
                    - `MainLibrary.Exec` **Diag_System**
                      - python:
                        ```python
                        print "Establishing Diagnostic communication"
                        ```
                    - `Standard.LibraryLinkBlock` **Sti_KL30_Reset** -> `Project_Lib_BEG.Sti_KL30_Reset` **[DISABLED]**
                    - `RemoteDiagnosticsCOM.SelectProject` **Select Diag_System project**
                  - `MainLibrary.Serial` **Serial1**
                    - `RemoteDiagnosticsCOM.SelectProject` **XCP_System_Project**
                    - `RemoteCalibrationCOM.SelectProject` **SelectProject**
                    - `RemoteCalibrationCOM.SwitchOffline` **SwitchOffline**
                  - `Standard.LibraryLinkBlock` **StopOnlineCalibration** -> `ControlDesk Access.StopOnlineCalibration`
                  - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
                    - param `Time` (in=True out=True) = `1`
                  - `Standard.LibraryLinkBlock` **StartOnlineCalibration** -> `ControlDesk Access.StartOnlineCalibration`
                  - `RemoteCalibrationCOM.SwitchOnline` **SwitchOnline** **[DISABLED]**
                - `MainLibrary.Exec` **Sequence_time**
                  - python:
                    ```python
                    import time
                    SequenceStartTime = time.time()
                    ```
                - `MainLibrary.Serial` **Init_RTSignals** **[DISABLED]**
                - `MainLibrary.Serial` **Init_Codings** **[DISABLED]**
                - `MainLibrary.Exec` **Initialisierung beendet**
                  - python:
                    ```python
                    #print '\n\n#################################################################'
                    #print '\n\tInitialisierung beendet'
                    #print '\n#################################################################'
                    
                    lokaleAnpassung      = {}
                    lokaleParametrierung = {}
                    ```
            - `MainLibrary.Serial` **Lock_Validity_Signal**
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
                - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                  - param `Value` (in=True out=False) = `0`
                - `MainLibrary.Exec` **Exec1**
                  - python:
                    ```python
                    print '***Latches unlocked***'
                    ```
                - `MainLibrary.Serial` **TrunkClose**
                  - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                    - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Gangwahl/P_Verriegelt@S_State/Control/Value`
                    - param `Value` (in=True out=False) = `0`
                  - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                    - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A49_trunk_latch_ajar_switch/Control/Value`
                    - param `Value` (in=True out=False) = `0`
                  - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                    - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Aussenlicht_Heck/C41_trunk_power_striker_extended_switch/Control/Value`
                    - param `Value` (in=True out=False) = `1`
                - `MainLibrary.Exec` **Exec4**
                  - python:
                    ```python
                    print '***Trunk Closed***'
                    ```
                - `MainLibrary.Serial` **Lock**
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
                    - `Standard.LibraryLinkBlock` **Wait3** -> `BCM Common Library.Wait`
                      - param `Time` (in=True out=True) = `1`
                  - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                    - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                    - param `Value` (in=True out=False) = `0`
                  - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
                    - param `Time` (in=True out=True) = `2`
                - `MainLibrary.Exec` **Exec3**
                  - python:
                    ```python
                    print '***Doors locked in order to set lock validity signal to valid***'
                    ```
                - `MainLibrary.Serial` **Unlock**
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
                  - `Standard.LibraryLinkBlock` **Write5** -> `XIL API Convenience.Write`
                    - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                    - param `Value` (in=True out=False) = `0`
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
            - `MainLibrary.Exec` **OutputFenster**
              - python:
                ```python
                print ""
                print ""
                print "########################################################"
                print "# Initialization Complete..."
                print "########################################################"
                print ""
                print ""
                
                ```
            - `Standard.LibraryLinkBlock` **Proxy_write** -> `Project_Library_F175.Proxy_write`
              - param `Parameter` (in=True out=True) = `Power_Unit`
              - param `Value` (in=True out=True) = `1`
          - `MainLibrary.Serial` **_impl_F175**
            - condition: `self.LockValidData == 1`
            - `Standard.LibraryLinkBlock` **Reset** -> `Test Builder.Reset`
              - param `Attributes` (in=True out=False) = `{}`
            - `MetaTemplate.Frame` **Impl1** -> `Test Builder.Step`
              - attr: State=PrototypeInstance
              - param `Attributes` (in=True out=False) = `{}`
              - `MetaTemplate.ActualBlockSlot` **Body**
                - `MainLibrary.Exec` **Exec** **[DISABLED]**
                  - python:
                    ```python
                    del dict
                    ```
                - `Report.AddText` **Mapping files Initalization**
                - `MainLibrary.Serial` **Init_Mappings_GlobalVariables**
                  - `MainLibrary.Exec` **OutputFenster**
                    - python:
                      ```python
                      print " Initialization of Mapping Files started..."
                      
                      
                      ```
                  - `Report.AddText` **Initalization of Codings**
                  - `MainLibrary.ExecFile` **GlobaleVariablen**
                    - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\Global_Variables.py`
                  - `MainLibrary.ExecFile` **Funktionen**
                    - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\Functions.py`
                  - `MainLibrary.ExecFile` **XCP_map**
                    - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_XCP_Sys_a2l.py`
                  - `MainLibrary.ExecFile` **Proxi_Config**
                    - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_Proxi_Config.py`
                  - `MainLibrary.ExecFile` **Proxi_Value** **[DISABLED]**
                    - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_Proxi_Value.py`
                  - `MainLibrary.ExecFile` **P_Parm_Config**
                    - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_P_param_Config.py`
                  - `MainLibrary.ExecFile` **FIU_Mapping**
                    - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\FIU_mapping.py`
                  - `MainLibrary.ExecFile` **BCM_Msg_ID**
                    - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\BCM_Msg_ID.py`
                - `MainLibrary.Serial` **MAPort**
                  - `Report.AddText` **MAPort Initalization**
                  - `MainLibrary.Exec` **MAPort**
                    - python:
                      ```python
                      print "Initalizing MAPort..."
                      import platform
                      CurrentPC = platform.node()
                      
                      if CurrentPC == "BANI-C-004J0":
                          self.MAPortConfiguration = {u'ApplicationPath': str('P:\\Ferrari\\Model_Exp_Files_Ferrari\\CDNG_Experiment\\Project_BCM_Ferrari\\Variable Descriptions\\BEG_BCM_SCLX_Ferrari_F175.sdf\\BEG_BCM_SCLX_Ferrari_F175.sdf'), u'PlatformIdentifier' : u'SCALEXIO'}
                      else:
                          self.MAPortConfiguration = {u'ApplicationPath': str('P:\\Ferrari\Model_Exp_Files_Ferrari\\CDNG_Experiment\\Project_BCM_Ferrari\\Variable Descriptions\\bcm_37w.sdf\\bcm_37w.sdf'), u'PlatformIdentifier' : u'ds1006'}
                      ```
                  - `Standard.LibraryLinkBlock` **InitMAPort** -> `XIL API Convenience.InitMAPort`
                    - param `MAPortConfiguration` (in=True out=False) = `{u'ApplicationPath': u'', u'PlatformIdentifier': u''}`
                    - param `Vendor` (in=True out=False) = `dSPACE`
                  - `MainLibrary.Exec` **MAPort1**
                    - python:
                      ```python
                      print "MAPort Initalized"
                      ```
                - `MainLibrary.Exec` **CurrentPC** **[DISABLED]**
                  - python:
                    ```python
                    CurrentPC = platform.node()
                    ```
                - `MainLibrary.Serial` **Diag_comm** **[DISABLED]**
                  - `MainLibrary.Serial` **Serial**
                    - `Report.AddText` **Diag comm Initalization**
                    - `MainLibrary.Exec` **Diag_System**
                      - python:
                        ```python
                        print "Establishing Diagnostic communication"
                        ```
                    - `Standard.LibraryLinkBlock` **Sti_KL30_Reset** -> `Project_Lib_BEG.Sti_KL30_Reset` **[DISABLED]**
                    - `RemoteDiagnosticsCOM.SelectProject` **Select Diag_System project**
                  - `MainLibrary.Serial` **Serial1**
                    - `RemoteDiagnosticsCOM.SelectProject` **XCP_System_Project**
                    - `RemoteCalibrationCOM.SelectProject` **SelectProject**
                    - `RemoteCalibrationCOM.SwitchOffline` **SwitchOffline**
                  - `Standard.LibraryLinkBlock` **StopOnlineCalibration** -> `ControlDesk Access.StopOnlineCalibration`
                  - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
                    - param `Time` (in=True out=True) = `1`
                  - `Standard.LibraryLinkBlock` **StartOnlineCalibration** -> `ControlDesk Access.StartOnlineCalibration`
                  - `RemoteCalibrationCOM.SwitchOnline` **SwitchOnline** **[DISABLED]**
                - `MainLibrary.Exec` **Sequence_time**
                  - python:
                    ```python
                    import time
                    SequenceStartTime = time.time()
                    ```
                - `MainLibrary.Serial` **Init_RTSignals** **[DISABLED]**
                - `MainLibrary.Serial` **Init_Codings** **[DISABLED]**
                - `MainLibrary.Exec` **Initialisierung beendet**
                  - python:
                    ```python
                    #print '\n\n#################################################################'
                    #print '\n\tInitialisierung beendet'
                    #print '\n#################################################################'
                    
                    lokaleAnpassung      = {}
                    lokaleParametrierung = {}
                    ```
            - `MainLibrary.Serial` **Lock_Validity_Signal**
              - condition: `self.LockValidData == 1`
              - param `LockValidData` (in=True out=True) = `1L`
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
                - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                  - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                  - param `Value` (in=True out=False) = `0`
                - `MainLibrary.Exec` **Exec1**
                  - python:
                    ```python
                    print '***Latches unlocked***'
                    ```
                - `MainLibrary.Serial` **TrunkClose**
                  - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
                    - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Gangwahl/P_Verriegelt@S_State/Control/Value`
                    - param `Value` (in=True out=False) = `0`
                  - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
                    - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/ZV_DWA/A49_trunk_latch_ajar_switch/Control/Value`
                    - param `Value` (in=True out=False) = `0`
                  - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                    - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Aussenlicht_Heck/C41_trunk_power_striker_extended_switch/Control/Value`
                    - param `Value` (in=True out=False) = `1`
                - `MainLibrary.Exec` **Exec4**
                  - python:
                    ```python
                    print '***Trunk Closed***'
                    ```
                - `MainLibrary.Serial` **Lock**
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
                  - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
                    - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                    - param `Value` (in=True out=False) = `0`
                  - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
                    - param `Time` (in=True out=True) = `2`
                - `MainLibrary.Exec` **Exec3**
                  - python:
                    ```python
                    print '***Doors locked in order to set lock validity signal to valid***'
                    ```
                - `MainLibrary.Serial` **Unlock**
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
                  - `Standard.LibraryLinkBlock` **Write5** -> `XIL API Convenience.Write`
                    - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/RFHUB1/TX/RFFuncReq`
                    - param `Value` (in=True out=False) = `0`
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
            - `MainLibrary.Exec` **OutputFenster**
              - python:
                ```python
                print ""
                print ""
                print "########################################################"
                print "# Initialization Complete..."
                print "########################################################"
                print ""
                print ""
                
                ```
            - `Standard.LibraryLinkBlock` **Proxy_write** -> `Project_Library_F175.Proxy_write`
              - param `Parameter` (in=True out=True) = `Power_Unit`
              - param `Value` (in=True out=True) = `1`
