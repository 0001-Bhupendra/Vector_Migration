# sys_F858_NBC_Night_DaySts_for_IE to Day

Source: `5A2CC707-3100-47F1-8C1F-4069A55DDC7D.tbx`

- `MainLibrary.Serial` **sys_F858_NBC_Night_DaySts_for_IE to Day**
  - condition: `self.Night_DaySts == "Night(0)"`
  - condition: `self.Vehicle_Variant == "167"`
  - condition: `self.Night_DaySts == "Night(0)"`
  - condition: `self.Night_DaySts == "Night(0)"`
  - param `Night_DaySts` (in=True out=True) = `Night(0)`
  - `MainLibrary.Serial` **sys_F858_NBC_Night_DaySts_for_IE to Day** **[DISABLED]**
    - condition: `self.Night_DaySts == "Night(0)"`
    - param `Night_DaySts` (in=True out=True) = `Night(0)`
    - `MainLibrary.Serial` **Serial**
      - condition: `self.Night_DaySts == "Night(0)"`
      - param `p_F858_T_Day` (in=True out=True) = `5.0`
      - param `F_Value` (in=True out=True) = `Night(0)`
      - param `i` (in=True out=True) = `0`
      - `MainLibrary.Exec` **Exec**
        - python:
          ```python
          self.i = 0
          self.F_Value == ''
          ```
      - `Report.CreateSubreport` **CreateSubreport**
        - condition: `self.Night_DaySts == "Night(0)"`
        - `Standard.LibraryLinkBlock` **Proxy_write** -> `Project_Library_F175.Proxy_write`
          - param `Parameter` (in=True out=True) = `Rain_twilight`
          - param `Value` (in=True out=True) = `1`
        - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
          - param `Time` (in=True out=True) = `2.0`
        - `MainLibrary.Serial` **Read P_Parma**
          - condition: `self.Night_DaySts == "Night(0)"`
          - param `ResultData` (in=True out=True) = `{}`
          - `Standard.LibraryLinkBlock` **DirectExecuteHexService1** -> `ControlDesk Access.DirectExecuteHexService`
            - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
            - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
            - param `PDU` (in=1 out=0) = `[u'0x22', u'0x01', u'0x1E']`
            - param `ResultData` (in=0 out=1) = `{}`
          - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
            - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
            - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
            - param `PDU` (in=1 out=0) = `[u'0x22', u'0x01', u'0x1E']`
            - param `ResultData` (in=0 out=1) = `{}`
          - `Report.AddTable` **AddTable**
          - `MainLibrary.Exec` **Exec**
            - python:
              ```python
              lst = self.ResultData['Responses']
              res = lst[0]
              data = res['RESPONSE_PDU']
              
              if data[0] == 98:
                  #print "read done"
                  print data
                  x = data[3]
                  #print x
                  y = x * 0.5
                  #print y
                  
              else:
                  y = 6.0
                  
              
              self.p_F858_T_Day = y + 1
              print self.p_F858_T_Day
              ```
          - `MainLibrary.Serial` **_init_**
            - `Standard.LibraryLinkBlock` **si_sys_Global_C1CAN_Enable** -> `BCM Common Library.RT_WriteVariable`
              - param `VariableName` (in=True out=False) = `si_sys_Global_C1CAN_Enable`
              - param `Value` (in=True out=True) = `1`
            - `Standard.LibraryLinkBlock` **si_sys_F091_ELL_STS_LH_Door_Status** -> `BCM Common Library.RT_WriteVariable`
              - param `VariableName` (in=True out=False) = `si_sys_ELL_STS_LH_Door_Status`
              - param `Value` (in=True out=True) = `1`
            - `Standard.LibraryLinkBlock` **si_sys_F091_ELR_STS_RH_Door_Status** -> `BCM Common Library.RT_WriteVariable`
              - param `VariableName` (in=True out=False) = `si_sys_ELR_STS_RH_Door_Status`
              - param `Value` (in=True out=True) = `1`
            - `Standard.LibraryLinkBlock` **si_sys_F091_ELR_STS_Rear_LV_Door_Status** -> `BCM Common Library.RT_WriteVariable`
              - param `VariableName` (in=True out=False) = `si_sys_ERL_STS_LV_Door_Status`
              - param `Value` (in=True out=True) = `1`
            - `Standard.LibraryLinkBlock` **si_sys_F091_ERR_STS_Rear_RV_Door_Status** -> `BCM Common Library.RT_WriteVariable`
              - param `VariableName` (in=True out=False) = `si_sys_ERR_STS_RV_Door_Status`
              - param `Value` (in=True out=True) = `1`
            - `Standard.LibraryLinkBlock` **si_sys_LCC_LockUnlockDoors_Button** -> `BCM Common Library.RT_WriteVariable`
              - param `VariableName` (in=True out=False) = `si_sys_LCC_LockUnlockDoors_Button`
              - param `Value` (in=True out=True) = `0`
          - `MainLibrary.IfThenElse` **IfThenElse**
            - condition: `self.Night_DaySts == "Night(0)"`
            - condition: `self.Night_DaySts == "Night(0)"`
            - condition: `self.Night_DaySts == "Night(0)"`
            - `Standard.LibraryLinkBlock` **si_sys_RLS_Data_LightSensorSelected** -> `BCM Common Library.RT_WriteVariable`
              - param `VariableName` (in=True out=False) = `si_sys_RLS_Data_LightSensorSelected`
              - param `Value` (in=True out=True) = `1`
            - `Standard.LibraryLinkBlock` **si_sys_RLS_Data_HeadLampActivation** -> `BCM Common Library.RT_WriteVariable`
              - param `VariableName` (in=True out=False) = `si_sys_RLS_Data_HeadLampActivation`
              - param `Value` (in=True out=True) = `1`
            - `MainLibrary.Exec` **Exec** **[DISABLED]**
              - python:
                ```python
                self.Current_State = "Night(0)"
                ```
            - `Standard.LibraryLinkBlock` **si_sys_RLS_Data_LightSensorSelected** -> `BCM Common Library.RT_WriteVariable`
              - param `VariableName` (in=True out=False) = `si_sys_RLS_Data_LightSensorSelected`
              - param `Value` (in=True out=True) = `1`
            - `Standard.LibraryLinkBlock` **si_sys_RLS_Data_HeadLampActivation** -> `BCM Common Library.RT_WriteVariable`
              - param `VariableName` (in=True out=False) = `si_sys_RLS_Data_HeadLampActivation`
              - param `Value` (in=True out=True) = `0`
            - `MainLibrary.Sleep` **Sleep**
            - `MainLibrary.Exec` **Exec** **[DISABLED]**
              - python:
                ```python
                self.Current_State = "Day(1)"
                ```
          - `MainLibrary.Serial` **Read F_value**
            - param `F_Value` (in=True out=True) = `Night(0)`
            - param `Variant` (in=True out=True) = `FALSE`
            - `Standard.LibraryLinkBlock` **ReadVariableValue** -> `ControlDesk Access.ReadVariableValue`
              - param `PlatformName` (in=1 out=0) = `XCP`
              - param `VariableUniqueName` (in=1 out=0) = `MCore_DeNightDaySts_for_IE`
              - param `ValueType` (in=True out=False) = `Converted`
              - param `VariableValue` (in=0 out=1) = `FALSE`
            - `MainLibrary.Exec` **Exec**
              - python:
                ```python
                if self.Variant == "FALSE":
                    self.F_Value = "Night(0)"
                    
                else:
                    self.F_Value = "Day(1)"
                    
                
                
                self.i = self.i + 1
                
                print self.i
                print self.Night_DaySts
                print self.F_Value
                ```
      - `MainLibrary.Serial` **Report**
        - param `Print_Result` (in=True out=True) = `[[u'Night(0)', 'Night(0)', 'Passed']]`
        - param `Color` (in=True out=True) = `[['black', 'black', 'black'], ['blue', 'blue', 'green']]`
        - param `Verdict` (in=True out=True) = `Passed`
        - `MainLibrary.Exec` **Exec**
          - python:
            ```python
            if self.F_Value == self.Night_DaySts:
                self.Verdict = "Passed"
                #print "pass"
                self.Print_Result =  [[self.Night_DaySts,self.F_Value, 'Passed']]
                self.Color = [['black','black','black'],['blue','blue','green']]
                
            else:
                self.Verdict = "Failed"
                #print "fail"
                self.Print_Result =  [[self.Night_DaySts,self.F_Value, 'Failed']]
                self.Color = [['black','black','black'],['blue','blue','red']]
                
            
            print self.i
            ```
        - `Report.AddTable` **AddTable**
        - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
          - attr: State=PrototypeInstance
          - param `Attributes` (in=True out=False) = `{}`
  - `MainLibrary.Serial` **sys_F858_NBC_Night_DaySts_for_IE to Day1**
    - condition: `self.Vehicle_Variant == "167"`
    - condition: `self.Night_DaySts == "Night(0)"`
    - condition: `self.Night_DaySts == "Night(0)"`
    - param `Night_DaySts` (in=True out=True) = `Night(0)`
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
    - `MainLibrary.IfThenElse` **IfThenElse**
      - condition: `self.Vehicle_Variant == "167"`
      - condition: `self.Night_DaySts == "Night(0)"`
      - condition: `self.Vehicle_Variant == "167"`
      - condition: `self.Vehicle_Variant == "167"`
      - condition: `self.Night_DaySts == "Night(0)"`
      - condition: `self.Night_DaySts == "Night(0)"`
      - condition: `self.Night_DaySts == "Night(0)"`
      - `MainLibrary.Serial` **Serial**
        - condition: `self.Night_DaySts == "Night(0)"`
        - param `p_F858_T_Day` (in=True out=True) = `6.0`
        - param `F_Value` (in=True out=True) = `Night(0)`
        - param `i` (in=True out=True) = `0`
        - `MainLibrary.Exec` **Exec**
          - python:
            ```python
            self.i = 0
            self.F_Value == ''
            ```
        - `Report.CreateSubreport` **CreateSubreport**
          - condition: `self.Night_DaySts == "Night(0)"`
          - `Standard.LibraryLinkBlock` **Proxy_write** -> `Project_Library_F175.Proxy_write`
            - param `Parameter` (in=True out=True) = `Rain_twilight`
            - param `Value` (in=True out=True) = `1`
          - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `2.0`
          - `MainLibrary.Serial` **Read P_Parma**
            - condition: `self.Night_DaySts == "Night(0)"`
            - param `ResultData` (in=True out=True) = `{}`
            - `Standard.LibraryLinkBlock` **DirectExecuteHexService1** -> `ControlDesk Access.DirectExecuteHexService`
              - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
              - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
              - param `PDU` (in=1 out=0) = `[u'0x22', u'0x01', u'0x1E']`
              - param `ResultData` (in=0 out=1) = `{}`
            - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
              - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
              - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
              - param `PDU` (in=1 out=0) = `[u'0x22', u'0x01', u'0x1E']`
              - param `ResultData` (in=0 out=1) = `{}`
            - `Report.AddTable` **AddTable**
            - `MainLibrary.Exec` **Exec**
              - python:
                ```python
                lst = self.ResultData['Responses']
                res = lst[0]
                data = res['RESPONSE_PDU']
                
                if data[0] == 98:
                    #print "read done"
                    print data
                    x = data[3]
                    #print x
                    y = x * 0.5
                    #print y
                    
                else:
                    y = 6.0
                    
                
                self.p_F858_T_Day = y + 1
                print self.p_F858_T_Day
                ```
            - `MainLibrary.Serial` **_init_**
              - `Standard.LibraryLinkBlock` **si_sys_Global_C1CAN_Enable** -> `BCM Common Library.RT_WriteVariable`
                - param `VariableName` (in=True out=False) = `si_sys_Global_C1CAN_Enable`
                - param `Value` (in=True out=True) = `1`
              - `Standard.LibraryLinkBlock` **si_sys_F091_ELL_STS_LH_Door_Status** -> `BCM Common Library.RT_WriteVariable`
                - param `VariableName` (in=True out=False) = `si_sys_ELL_STS_LH_Door_Status`
                - param `Value` (in=True out=True) = `1`
              - `Standard.LibraryLinkBlock` **si_sys_F091_ELR_STS_RH_Door_Status** -> `BCM Common Library.RT_WriteVariable`
                - param `VariableName` (in=True out=False) = `si_sys_ELR_STS_RH_Door_Status`
                - param `Value` (in=True out=True) = `1`
              - `Standard.LibraryLinkBlock` **si_sys_F091_ELR_STS_Rear_LV_Door_Status** -> `BCM Common Library.RT_WriteVariable` **[DISABLED]**
                - param `VariableName` (in=True out=False) = `si_sys_ERL_STS_LV_Door_Status`
                - param `Value` (in=True out=True) = `1`
              - `Standard.LibraryLinkBlock` **si_sys_F091_ERR_STS_Rear_RV_Door_Status** -> `BCM Common Library.RT_WriteVariable` **[DISABLED]**
                - param `VariableName` (in=True out=False) = `si_sys_ERR_STS_RV_Door_Status`
                - param `Value` (in=True out=True) = `1`
              - `Standard.LibraryLinkBlock` **si_sys_LCC_LockUnlockDoors_Button** -> `BCM Common Library.RT_WriteVariable`
                - param `VariableName` (in=True out=False) = `si_sys_LCC_LockUnlockDoors_Button`
                - param `Value` (in=True out=True) = `0`
            - `MainLibrary.IfThenElse` **IfThenElse**
              - condition: `self.Night_DaySts == "Night(0)"`
              - condition: `self.Night_DaySts == "Night(0)"`
              - condition: `self.Night_DaySts == "Night(0)"`
              - `Standard.LibraryLinkBlock` **si_sys_RLS_Data_LightSensorSelected** -> `BCM Common Library.RT_WriteVariable`
                - param `VariableName` (in=True out=False) = `si_sys_RLS_Data_LightSensorSelected`
                - param `Value` (in=True out=True) = `1`
              - `Standard.LibraryLinkBlock` **si_sys_RLS_Data_HeadLampActivation** -> `BCM Common Library.RT_WriteVariable`
                - param `VariableName` (in=True out=False) = `si_sys_RLS_Data_HeadLampActivation`
                - param `Value` (in=True out=True) = `1`
              - `MainLibrary.Exec` **Exec** **[DISABLED]**
                - python:
                  ```python
                  self.Current_State = "Night(0)"
                  ```
              - `Standard.LibraryLinkBlock` **si_sys_RLS_Data_LightSensorSelected** -> `BCM Common Library.RT_WriteVariable`
                - param `VariableName` (in=True out=False) = `si_sys_RLS_Data_LightSensorSelected`
                - param `Value` (in=True out=True) = `1`
              - `Standard.LibraryLinkBlock` **si_sys_RLS_Data_HeadLampActivation** -> `BCM Common Library.RT_WriteVariable`
                - param `VariableName` (in=True out=False) = `si_sys_RLS_Data_HeadLampActivation`
                - param `Value` (in=True out=True) = `0`
              - `MainLibrary.Sleep` **Sleep**
              - `MainLibrary.Exec` **Exec** **[DISABLED]**
                - python:
                  ```python
                  self.Current_State = "Day(1)"
                  ```
            - `MainLibrary.Serial` **Read F_value**
              - param `F_Value` (in=True out=True) = `Night(0)`
              - param `Variant` (in=True out=True) = `FALSE`
              - `Standard.LibraryLinkBlock` **ReadVariableValue** -> `ControlDesk Access.ReadVariableValue`
                - param `PlatformName` (in=1 out=0) = `XCP`
                - param `VariableUniqueName` (in=1 out=0) = `MCore_DeNightDaySts_for_IE`
                - param `ValueType` (in=True out=False) = `Converted`
                - param `VariableValue` (in=0 out=1) = `FALSE`
              - `MainLibrary.Exec` **Exec**
                - python:
                  ```python
                  if self.Variant == "FALSE":
                      self.F_Value = "Night(0)"
                      
                  else:
                      self.F_Value = "Day(1)"
                      
                  
                  
                  self.i = self.i + 1
                  
                  print self.i
                  print self.Night_DaySts
                  print self.F_Value
                  ```
        - `MainLibrary.Serial` **Report**
          - param `Print_Result` (in=True out=True) = `[[u'Night(0)', 'Night(0)', 'Passed']]`
          - param `Color` (in=True out=True) = `[['black', 'black', 'black'], ['blue', 'blue', 'green']]`
          - param `Verdict` (in=True out=True) = `Passed`
          - `Report.AddTable` **AddTable**
          - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
            - attr: State=PrototypeInstance
            - param `Attributes` (in=True out=False) = `{}`
      - `MainLibrary.Serial` **Serial**
        - condition: `self.Night_DaySts == "Night(0)"`
        - param `p_F858_T_Day` (in=True out=True) = `5.0`
        - param `F_Value` (in=True out=True) = `Night(0)`
        - param `i` (in=True out=True) = `0`
        - `MainLibrary.Exec` **Exec**
          - python:
            ```python
            self.i = 0
            self.F_Value == ''
            ```
        - `Report.CreateSubreport` **CreateSubreport**
          - condition: `self.Night_DaySts == "Night(0)"`
          - `Standard.LibraryLinkBlock` **Proxy_write** -> `Project_Library_F175.Proxy_write`
            - param `Parameter` (in=True out=True) = `Rain_twilight`
            - param `Value` (in=True out=True) = `1`
          - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `2.0`
          - `MainLibrary.Serial` **Read P_Parma**
            - condition: `self.Night_DaySts == "Night(0)"`
            - param `ResultData` (in=True out=True) = `{}`
            - `Standard.LibraryLinkBlock` **DirectExecuteHexService1** -> `ControlDesk Access.DirectExecuteHexService`
              - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
              - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
              - param `PDU` (in=1 out=0) = `[u'0x22', u'0x01', u'0x1E']`
              - param `ResultData` (in=0 out=1) = `{}`
            - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
              - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
              - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
              - param `PDU` (in=1 out=0) = `[u'0x22', u'0x01', u'0x1E']`
              - param `ResultData` (in=0 out=1) = `{}`
            - `Report.AddTable` **AddTable**
            - `MainLibrary.Exec` **Exec**
              - python:
                ```python
                lst = self.ResultData['Responses']
                res = lst[0]
                data = res['RESPONSE_PDU']
                
                if data[0] == 98:
                    #print "read done"
                    print data
                    x = data[3]
                    #print x
                    y = x * 0.5
                    #print y
                    
                else:
                    y = 6.0
                    
                
                self.p_F858_T_Day = y + 1
                print self.p_F858_T_Day
                ```
            - `MainLibrary.Serial` **_init_**
              - `Standard.LibraryLinkBlock` **si_sys_Global_C1CAN_Enable** -> `BCM Common Library.RT_WriteVariable`
                - param `VariableName` (in=True out=False) = `si_sys_Global_C1CAN_Enable`
                - param `Value` (in=True out=True) = `1`
              - `Standard.LibraryLinkBlock` **si_sys_F091_ELL_STS_LH_Door_Status** -> `BCM Common Library.RT_WriteVariable`
                - param `VariableName` (in=True out=False) = `si_sys_ELL_STS_LH_Door_Status`
                - param `Value` (in=True out=True) = `1`
              - `Standard.LibraryLinkBlock` **si_sys_F091_ELR_STS_RH_Door_Status** -> `BCM Common Library.RT_WriteVariable`
                - param `VariableName` (in=True out=False) = `si_sys_ELR_STS_RH_Door_Status`
                - param `Value` (in=True out=True) = `1`
              - `Standard.LibraryLinkBlock` **si_sys_F091_ELR_STS_Rear_LV_Door_Status** -> `BCM Common Library.RT_WriteVariable`
                - param `VariableName` (in=True out=False) = `si_sys_ERL_STS_LV_Door_Status`
                - param `Value` (in=True out=True) = `1`
              - `Standard.LibraryLinkBlock` **si_sys_F091_ERR_STS_Rear_RV_Door_Status** -> `BCM Common Library.RT_WriteVariable`
                - param `VariableName` (in=True out=False) = `si_sys_ERR_STS_RV_Door_Status`
                - param `Value` (in=True out=True) = `1`
              - `Standard.LibraryLinkBlock` **si_sys_LCC_LockUnlockDoors_Button** -> `BCM Common Library.RT_WriteVariable`
                - param `VariableName` (in=True out=False) = `si_sys_LCC_LockUnlockDoors_Button`
                - param `Value` (in=True out=True) = `0`
            - `MainLibrary.IfThenElse` **IfThenElse**
              - condition: `self.Night_DaySts == "Night(0)"`
              - condition: `self.Night_DaySts == "Night(0)"`
              - condition: `self.Night_DaySts == "Night(0)"`
              - `Standard.LibraryLinkBlock` **si_sys_RLS_Data_LightSensorSelected** -> `BCM Common Library.RT_WriteVariable`
                - param `VariableName` (in=True out=False) = `si_sys_RLS_Data_LightSensorSelected`
                - param `Value` (in=True out=True) = `1`
              - `Standard.LibraryLinkBlock` **si_sys_RLS_Data_HeadLampActivation** -> `BCM Common Library.RT_WriteVariable`
                - param `VariableName` (in=True out=False) = `si_sys_RLS_Data_HeadLampActivation`
                - param `Value` (in=True out=True) = `1`
              - `MainLibrary.Exec` **Exec** **[DISABLED]**
                - python:
                  ```python
                  self.Current_State = "Night(0)"
                  ```
              - `Standard.LibraryLinkBlock` **si_sys_RLS_Data_LightSensorSelected** -> `BCM Common Library.RT_WriteVariable`
                - param `VariableName` (in=True out=False) = `si_sys_RLS_Data_LightSensorSelected`
                - param `Value` (in=True out=True) = `1`
              - `Standard.LibraryLinkBlock` **si_sys_RLS_Data_HeadLampActivation** -> `BCM Common Library.RT_WriteVariable`
                - param `VariableName` (in=True out=False) = `si_sys_RLS_Data_HeadLampActivation`
                - param `Value` (in=True out=True) = `0`
              - `MainLibrary.Sleep` **Sleep**
              - `MainLibrary.Exec` **Exec** **[DISABLED]**
                - python:
                  ```python
                  self.Current_State = "Day(1)"
                  ```
            - `MainLibrary.Serial` **Read F_value**
              - param `F_Value` (in=True out=True) = `Night(0)`
              - param `Variant` (in=True out=True) = `FALSE`
              - `Standard.LibraryLinkBlock` **ReadVariableValue** -> `ControlDesk Access.ReadVariableValue`
                - param `PlatformName` (in=1 out=0) = `XCP`
                - param `VariableUniqueName` (in=1 out=0) = `MCore_DeNightDaySts_for_IE`
                - param `ValueType` (in=True out=False) = `Converted`
                - param `VariableValue` (in=0 out=1) = `FALSE`
              - `MainLibrary.Exec` **Exec**
                - python:
                  ```python
                  if self.Variant == "FALSE":
                      self.F_Value = "Night(0)"
                      
                  else:
                      self.F_Value = "Day(1)"
                      
                  
                  
                  self.i = self.i + 1
                  
                  print self.i
                  print self.Night_DaySts
                  print self.F_Value
                  ```
        - `MainLibrary.Serial` **Report**
          - param `Print_Result` (in=True out=True) = `[[u'Night(0)', 'Night(0)', 'Passed']]`
          - param `Color` (in=True out=True) = `[['black', 'black', 'black'], ['blue', 'blue', 'green']]`
          - param `Verdict` (in=True out=True) = `Passed`
          - `MainLibrary.Exec` **Exec**
            - python:
              ```python
              if self.F_Value == self.Night_DaySts:
                  self.Verdict = "Passed"
                  #print "pass"
                  self.Print_Result =  [[self.Night_DaySts,self.F_Value, 'Passed']]
                  self.Color = [['black','black','black'],['blue','blue','green']]
                  
              else:
                  self.Verdict = "Failed"
                  #print "fail"
                  self.Print_Result =  [[self.Night_DaySts,self.F_Value, 'Failed']]
                  self.Color = [['black','black','black'],['blue','blue','red']]
                  
              
              print self.i
              ```
          - `Report.AddTable` **AddTable**
          - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
            - attr: State=PrototypeInstance
            - param `Attributes` (in=True out=False) = `{}`
