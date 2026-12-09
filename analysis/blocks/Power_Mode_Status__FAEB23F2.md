# Power_Mode_Status

Source: `FAEB23F2-5BC4-42C9-BE9D-B0ADB3369654.tbx`

- `MainLibrary.Serial` **Power_Mode_Status**
  - condition: `self.Power_Mode == "Standard_Power_DID" or "Logistic_Mode_On_DID"`
  - condition: `self.Power_Mode == "Logistic_Mode_On_DID"`
  - condition: `self.i < 6 and Response_PDU_List[0] != 110`
  - condition: `self.i < 6 and Response_PDU_List[0] != 98`
  - condition: `self.i < 6 and Response_PDU_List[0] != 110`
  - condition: `self.i < 6 and Response_PDU_List[0] != 98`
  - `MainLibrary.Serial` **Serial**
    - condition: `self.Power_Mode == "Standard_Power_DID" or "Logistic_Mode_On_DID"`
    - condition: `self.Power_Mode == "Logistic_Mode_On_DID"`
    - condition: `self.i < 6 and Response_PDU_List[0] != 110`
    - condition: `self.i < 6 and Response_PDU_List[0] != 98`
    - condition: `self.i < 6 and Response_PDU_List[0] != 110`
    - condition: `self.i < 6 and Response_PDU_List[0] != 98`
    - param `i` (in=True out=True) = `0`
    - param `Result` (in=True out=True) = `True`
    - param `Print_Res` (in=True out=True) = `[['Standard_Power', 'Standard_Power', 'Pass']]`
    - param `Print_Color` (in=True out=True) = `[['black', 'black', 'black'], ['black', 'blue', 'green']]`
    - param `Verdict` (in=True out=True) = `Passed`
    - param `Message` (in=True out=True) = `Power mode status is in Standard_Power`
    - param `PowerModeSts_BHCAN` (in=True out=True) = `0L`
    - param `PowerModeSts_C1CAN` (in=True out=True) = `0L`
    - `Standard.LibraryLinkBlock` **RT_WriteVariable** -> `BCM Common Library.RT_WriteVariable`
      - param `VariableName` (in=True out=False) = `si_sys_TcSen_bTerm15_1`
      - param `Value` (in=True out=True) = `1`
    - `Standard.LibraryLinkBlock` **RT_WriteVariable1** -> `BCM Common Library.RT_WriteVariable`
      - param `VariableName` (in=True out=False) = `si_sys_TcSen_bTerm15_2`
      - param `Value` (in=True out=True) = `1`
    - `Standard.LibraryLinkBlock` **Proxy_write** -> `Project_Library_F175.Proxy_write`
      - param `Parameter` (in=True out=True) = `Logistic_Mode`
      - param `Value` (in=True out=True) = `1`
    - `Standard.LibraryLinkBlock` **Session_Control** -> `Project_Library_F175.Session_Control`
      - param `Session` (in=True out=True) = `Extended_Session`
    - `MainLibrary.IfThenElse` **IfThenElse**
      - condition: `self.Power_Mode == "Standard_Power_DID" or "Logistic_Mode_On_DID"`
      - condition: `self.Power_Mode == "Logistic_Mode_On_DID"`
      - condition: `self.i < 6 and Response_PDU_List[0] != 110`
      - condition: `self.i < 6 and Response_PDU_List[0] != 98`
      - condition: `self.i < 6 and Response_PDU_List[0] != 110`
      - condition: `self.i < 6 and Response_PDU_List[0] != 98`
      - condition: `self.Power_Mode == "Standard_Power_DID" or "Logistic_Mode_On_DID"`
      - condition: `self.Power_Mode == "Standard_Power_DID" or "Logistic_Mode_On_DID"`
      - condition: `self.Power_Mode == "Logistic_Mode_On_DID"`
      - condition: `self.i < 6 and Response_PDU_List[0] != 110`
      - condition: `self.i < 6 and Response_PDU_List[0] != 98`
      - condition: `self.i < 6 and Response_PDU_List[0] != 110`
      - condition: `self.i < 6 and Response_PDU_List[0] != 98`
      - `MainLibrary.IfThenElse` **IfThenElse**
        - condition: `self.Power_Mode == "Logistic_Mode_On_DID"`
        - condition: `self.i < 6 and Response_PDU_List[0] != 110`
        - condition: `self.i < 6 and Response_PDU_List[0] != 98`
        - condition: `self.Power_Mode == "Logistic_Mode_On_DID"`
        - condition: `self.Power_Mode == "Logistic_Mode_On_DID"`
        - condition: `self.i < 6 and Response_PDU_List[0] != 110`
        - condition: `self.i < 6 and Response_PDU_List[0] != 98`
        - condition: `self.i < 6 and Response_PDU_List[0] != 110`
        - condition: `self.i < 6 and Response_PDU_List[0] != 98`
        - condition: `self.i < 6 and Response_PDU_List[0] != 110`
        - condition: `self.i < 6 and Response_PDU_List[0] != 98`
        - `MainLibrary.Exec` **Exec1**
          - python:
            ```python
            self.i = 0
            
            ```
        - `MainLibrary.Repeat` **Repeat**
          - condition: `self.i < 6 and Response_PDU_List[0] != 110`
          - condition: `self.i < 6 and Response_PDU_List[0] != 110`
          - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
            - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
            - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
            - param `PDU` (in=1 out=0) = `[u'0x2E', u'0x29', u'0x49', u'0x01']`
          - `Report.CreateSubreport` **Diagnostic_Response**
            - `Report.AddTable` **AddTable**
          - `MainLibrary.Exec` **Exec1**
            - python:
              ```python
              x = self.Res_Data
              y = x['Responses']
              y = y[0]
              Response_PDU = y['RESPONSE_PDU']
              
              #print Response_PDU
              Response_PDU_List = []
              
              for x in Response_PDU:
                  Response_PDU_List.append(x)
                  
              print Response_PDU_List
              
              if Response_PDU_List[0] == 110 :
                  self.Result = "True"
              else:
                  self.i = self.i+1
                  self.Result = "False"
              
              
              ```
        - `MainLibrary.Exec` **Exec3**
          - python:
            ```python
            self.i = 0
            
            ```
        - `MainLibrary.Repeat` **Repeat1**
          - condition: `self.i < 6 and Response_PDU_List[0] != 98`
          - condition: `self.i < 6 and Response_PDU_List[0] != 98`
          - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
            - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
            - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
            - param `PDU` (in=1 out=0) = `[u'0x22', u'0x29', u'0x49']`
          - `Report.CreateSubreport` **Diagnostic_Response**
            - `Report.AddTable` **AddTable**
          - `MainLibrary.Exec` **Exec1**
            - python:
              ```python
              x = self.Res_Data
              y = x['Responses']
              y = y[0]
              Response_PDU = y['RESPONSE_PDU']
              
              #print Response_PDU
              Response_PDU_List = []
              
              for x in Response_PDU:
                  Response_PDU_List.append(x)
                  
              print Response_PDU_List
              
              if Response_PDU_List[0] == 98 :
                  self.Result = "True"
              else:
                  self.i = self.i+1
                  self.Result = "False"
              ```
        - `MainLibrary.Serial` **Serial**
          - `Standard.LibraryLinkBlock` **Read** -> `XIL API Convenience.Read`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_NBC_2/RX/PowerModeSts`
            - param `Value` (in=0 out=1) = `None`
            - param `OfflineValue` (in=True out=False) = `None`
          - `Standard.LibraryLinkBlock` **Read1** -> `XIL API Convenience.Read`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_B_CAN/RX/PowerModeSts`
            - param `Value` (in=0 out=1) = `None`
            - param `OfflineValue` (in=True out=False) = `None`
        - `MainLibrary.Exec` **Exec2**
          - python:
            ```python
            if Response_PDU_List[3] == 1 and self.PowerModeSts_BHCAN == 1 and self.PowerModeSts_C1CAN == 1 :
                self.Result = 'True'
                print 'Power mode status is in Logistic_Mode_On'
            else:
                self.Result = 'False'
                print 'Power mode status is in Standard_Power'
            
            if self.Result == 'True' :
                print "pass"
                self.Print_Res =  [['Logistic_Mode_On' , 'Logistic_Mode_On' , 'Pass']]
                self.Print_Color = [['black','black','black'],['black','blue' , 'green']]
                self.Verdict = 'Passed'
                self.Message = "Power mode status is in Logistic_Mode_On"
            else:
                print "fail"
                self.Print_Res=  [['Logistic_Mode_On', 'Standard_Power' , 'Fail']]
                self.Print_Color = [['black','black','black'],['black','blue', 'red']]
                self.Verdict = 'Failed'
                self.Message = "Power mode status is in Standard_Power"
            ```
        - `Report.AddTable` **AddTable**
        - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
          - attr: State=PrototypeInstance
          - param `Attributes` (in=True out=False) = `{}`
        - `MainLibrary.Exec` **Exec1**
          - python:
            ```python
            self.i = 0
            
            ```
        - `MainLibrary.Repeat` **Repeat**
          - condition: `self.i < 6 and Response_PDU_List[0] != 110`
          - condition: `self.i < 6 and Response_PDU_List[0] != 110`
          - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
            - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
            - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
            - param `PDU` (in=1 out=0) = `[u'0x2E', u'0x29', u'0x49', u'0x00']`
          - `Report.CreateSubreport` **Diagnostic_Response**
            - `Report.AddTable` **AddTable**
          - `MainLibrary.Exec` **Exec1**
            - python:
              ```python
              x = self.Res_Data
              y = x['Responses']
              y = y[0]
              Response_PDU = y['RESPONSE_PDU']
              
              #print Response_PDU
              Response_PDU_List = []
              
              for x in Response_PDU:
                  Response_PDU_List.append(x)
                  
              print Response_PDU_List
              
              if Response_PDU_List[0] == 110 :
                  self.Result = "True"
              else:
                  self.i = self.i+1
                  self.Result = "False"
              
              
              ```
        - `MainLibrary.Exec` **Exec3**
          - python:
            ```python
            self.i = 0
            
            ```
        - `MainLibrary.Repeat` **Repeat1**
          - condition: `self.i < 6 and Response_PDU_List[0] != 98`
          - condition: `self.i < 6 and Response_PDU_List[0] != 98`
          - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
            - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
            - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
            - param `PDU` (in=1 out=0) = `[u'0x22', u'0x29', u'0x49']`
          - `Report.CreateSubreport` **Diagnostic_Response**
            - `Report.AddTable` **AddTable**
          - `MainLibrary.Exec` **Exec1**
            - python:
              ```python
              x = self.Res_Data
              y = x['Responses']
              y = y[0]
              Response_PDU = y['RESPONSE_PDU']
              
              #print Response_PDU
              Response_PDU_List = []
              
              for x in Response_PDU:
                  Response_PDU_List.append(x)
                  
              print Response_PDU_List
              
              if Response_PDU_List[0] == 98 :
                  self.Result = "True"
              else:
                  self.i = self.i+1
                  self.Result = "False"
              ```
        - `MainLibrary.Serial` **Serial**
          - `Standard.LibraryLinkBlock` **Read** -> `XIL API Convenience.Read`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_NBC_2/RX/PowerModeSts`
            - param `Value` (in=0 out=1) = `None`
            - param `OfflineValue` (in=True out=False) = `None`
          - `Standard.LibraryLinkBlock` **Read1** -> `XIL API Convenience.Read`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_B_CAN/RX/PowerModeSts`
            - param `Value` (in=0 out=1) = `None`
            - param `OfflineValue` (in=True out=False) = `None`
        - `MainLibrary.Exec` **Exec2**
          - python:
            ```python
            if Response_PDU_List[3] == 0 and self.PowerModeSts_BHCAN == 0 and self.PowerModeSts_C1CAN == 0 :
                self.Result = 'True'
                print 'Power mode status is in Standard_Power'
            else:
                self.Result = 'False'
                print 'Power mode status is in Logistic_Mode_On'
            
            if self.Result == 'True' :
                print "pass"
                self.Print_Res =  [['Standard_Power' , 'Standard_Power' , 'Pass']]
                self.Print_Color = [['black','black','black'],['black','blue' , 'green']]
                self.Verdict = 'Passed'
                self.Message = "Power mode status is in Standard_Power"
            else:
                print "fail"
                self.Print_Res=  [['Standard_Power', 'Logistic_Mode_On' , 'Fail']]
                self.Print_Color = [['black','black','black'],['black','blue', 'red']]
                self.Verdict = 'Failed'
                self.Message = "Power mode status is in Logistic_Mode_On"
            ```
        - `Report.AddTable` **AddTable**
        - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
          - attr: State=PrototypeInstance
          - param `Attributes` (in=True out=False) = `{}`
      - `Operation` **Operation**
