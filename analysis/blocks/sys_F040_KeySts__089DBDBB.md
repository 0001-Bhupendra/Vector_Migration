# sys_F040_KeySts

Source: `089DBDBB-7D50-4818-999C-BBEB169F8D57.tbx`

- `MainLibrary.Serial` **sys_F040_KeySts**
  - condition: `self.P_State == self.KeySts`
  - condition: `False`
  - condition: `self.KeySts == "STOP(1)"`
  - condition: `self.P_State == 'PARK(2)'`
  - condition: `self.KeySts == "PARK(2)"`
  - condition: `self.KeySts == "ON(4)"`
  - condition: `self.KeySts == "CRANK(12)"`
  - param `KeySts` (in=True out=True) = `STOP(1)`
  - `MainLibrary.Serial` **sys_F040_KeySts**
    - condition: `self.P_State == self.KeySts`
    - condition: `False`
    - condition: `self.KeySts == "STOP(1)"`
    - condition: `self.P_State == 'PARK(2)'`
    - condition: `self.KeySts == "PARK(2)"`
    - condition: `self.KeySts == "ON(4)"`
    - condition: `self.KeySts == "CRANK(12)"`
    - param `KeySts` (in=True out=True) = `STOP(1)`
    - `MainLibrary.Serial` **Serial**
      - condition: `self.P_State == self.KeySts`
      - condition: `False`
      - condition: `self.KeySts == "STOP(1)"`
      - condition: `self.P_State == 'PARK(2)'`
      - condition: `self.KeySts == "PARK(2)"`
      - condition: `self.KeySts == "ON(4)"`
      - condition: `self.KeySts == "CRANK(12)"`
      - param `Value` (in=True out=True) = `1`
      - param `Ini_Value` (in=True out=True) = `1L`
      - param `Int` (in=True out=True) = `1L`
      - param `P_State` (in=True out=True) = `STOP(1)`
      - param `S_State` (in=True out=True) = `STOP(1)`
      - param `Verdict` (in=True out=True) = `Passed`
      - param `Print_Result` (in=True out=True) = `[['STOP(1)', u'STOP(1)', 'STOP(1)', 'Passed']]`
      - param `Color` (in=True out=True) = `[['black', 'black', 'black', 'black', 'black'], ['black', 'blue', 'blue', 'green']]`
      - `Report.CreateSubreport` **CreateSubreport**
        - condition: `self.P_State == self.KeySts`
        - condition: `False`
        - condition: `self.KeySts == "STOP(1)"`
        - condition: `self.P_State == 'PARK(2)'`
        - condition: `self.KeySts == "PARK(2)"`
        - condition: `self.KeySts == "ON(4)"`
        - condition: `self.KeySts == "CRANK(12)"`
        - `MainLibrary.Serial` **Serial1**
          - `Standard.LibraryLinkBlock` **Read** -> `XIL API Convenience.Read`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_B_CAN/RX/KeySts`
            - param `Value` (in=0 out=1) = `1L`
            - param `OfflineValue` (in=True out=False) = `1L`
          - `MainLibrary.Exec` **Exec**
            - python:
              ```python
              #print self.Int
              
              
              if self.Int == 1L:
                  self.P_State = "STOP(1)" 
              elif self.Int == 2L:
                  self.P_State = "PARK(2)" 
                  
              elif self.Int == 4L:
                  self.P_State = "ON(4)"
                  
              else: 
                  self.P_State = "CRANK(12)"
                  
              
              self.Msg ="Previous State is " + self.P_State
              ```
          - `Report.AddText` **AddText**
        - `MainLibrary.IfThenElse` **IfThenElse**
          - condition: `self.P_State == self.KeySts`
          - condition: `self.P_State == self.KeySts`
          - condition: `self.P_State == self.KeySts`
          - condition: `False`
          - condition: `self.KeySts == "STOP(1)"`
          - condition: `self.P_State == 'PARK(2)'`
          - condition: `self.KeySts == "PARK(2)"`
          - condition: `self.KeySts == "ON(4)"`
          - condition: `self.KeySts == "CRANK(12)"`
          - condition: `False`
          - condition: `self.KeySts == "STOP(1)"`
          - condition: `self.P_State == 'PARK(2)'`
          - condition: `self.KeySts == "PARK(2)"`
          - condition: `self.KeySts == "ON(4)"`
          - condition: `self.KeySts == "CRANK(12)"`
          - `MainLibrary.Exec` **Exec**
            - python:
              ```python
              #print self.Int
              
              self.S_State = self.P_State
              ```
          - `MainLibrary.Serial` **Initial_Condition**
            - condition: `False`
            - `Standard.LibraryLinkBlock` **Proxy_write** -> `Project_Library_F175.Proxy_write` **[DISABLED]**
              - param `Parameter` (in=True out=True) = `Power_Unit`
              - param `Value` (in=True out=True) = `1`
            - `Standard.LibraryLinkBlock` **RT_WriteVariable_3** -> `BCM Common Library.RT_WriteVariable`
              - param `VariableName` (in=True out=False) = `si_sys_NFR_NFR_Speed_FA`
              - param `Value` (in=True out=True) = `0`
            - `Standard.LibraryLinkBlock` **RT_WriteVariable_4** -> `BCM Common Library.RT_WriteVariable`
              - param `VariableName` (in=True out=False) = `si_sys_NFR_NFR_Speed_FA_FailSts`
              - param `Value` (in=True out=True) = `0`
            - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
              - param `Time` (in=True out=True) = `1`
            - `Standard.LibraryLinkBlock` **RT_WriteVariable_5** -> `BCM Common Library.RT_WriteVariable`
              - param `VariableName` (in=True out=False) = `si_sys_NCM_StopStartSts`
              - param `Value` (in=True out=True) = `0`
            - `MainLibrary.IfThenElse` **IfThenElse**
              - condition: `False`
              - condition: `False`
              - condition: `False`
              - `Operation` **Operation**
              - `Operation` **Operation**
          - `MainLibrary.Serial` **Logic**
            - condition: `self.KeySts == "STOP(1)"`
            - condition: `self.P_State == 'PARK(2)'`
            - condition: `self.KeySts == "PARK(2)"`
            - condition: `self.KeySts == "ON(4)"`
            - condition: `self.KeySts == "CRANK(12)"`
            - `MainLibrary.IfThenElse` **STOP(1)**
              - condition: `self.KeySts == "STOP(1)"`
              - condition: `self.P_State == 'PARK(2)'`
              - condition: `self.KeySts == "STOP(1)"`
              - condition: `self.KeySts == "STOP(1)"`
              - condition: `self.P_State == 'PARK(2)'`
              - `MainLibrary.IfThenElse` **IfThenElse**
                - condition: `self.P_State == 'PARK(2)'`
                - condition: `self.P_State == 'PARK(2)'`
                - condition: `self.P_State == 'PARK(2)'`
                - `Standard.LibraryLinkBlock` **RT_WriteVariables** -> `BCM Common Library.RT_WriteVariables`
                  - param `List` (in=True out=True) = `[{u'VariableName': u'si_sys_NPS_ParkingLightsCommand', u'Value': 0.0}, {u'VariableName': u'si_sys_TcSen_bTerm15_1', u'Value': 0.0}, {u'VariableName': u'si_sys_TcSen_bTerm15_2', u'Value': 0.0}, {u'VariableName': u'si_sys_TcSen_bTermS', u'Value': 0.0}, {u'VariableName': u'si_sys_NCM_EngineSts', u'Valu...`
                - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
                  - param `Time` (in=True out=True) = `0.5`
                - `Standard.LibraryLinkBlock` **RT_WriteVariables1** -> `BCM Common Library.RT_WriteVariables`
                  - param `List` (in=True out=True) = `[{u'VariableName': u'si_sys_NPS_ParkingLightsCommand', u'Value': 0.0}]`
                - `Standard.LibraryLinkBlock` **RT_WriteVariables** -> `BCM Common Library.RT_WriteVariables`
                  - param `List` (in=True out=True) = `[{u'VariableName': u'si_sys_TcSen_bTerm15_1', u'Value': 0.0}, {u'VariableName': u'si_sys_TcSen_bTerm15_2', u'Value': 0.0}, {u'VariableName': u'si_sys_TcSen_bTermS', u'Value': 0.0}, {u'VariableName': u'si_sys_NCM_EngineSts', u'Value': 0.0}, {u'VariableName': u'si_sys_NPS_ParkingLightsCommand', u'Valu...`
              - `MainLibrary.Exec` **Exec**
                - python:
                  ```python
                  self.Value = 1
                  ```
              - `Operation` **Operation**
            - `MainLibrary.IfThenElse` **PARK(2)**
              - condition: `self.KeySts == "PARK(2)"`
              - condition: `self.KeySts == "PARK(2)"`
              - condition: `self.KeySts == "PARK(2)"`
              - `Standard.LibraryLinkBlock` **RT_WriteVariables** -> `BCM Common Library.RT_WriteVariables`
                - param `List` (in=True out=True) = `[{u'VariableName': u'si_sys_TcSen_bTerm15_1', u'Value': 0.0}, {u'VariableName': u'si_sys_TcSen_bTerm15_2', u'Value': 0.0}, {u'VariableName': u'si_sys_TcSen_bTermS', u'Value': 0.0}, {u'VariableName': u'si_sys_NCM_EngineSts', u'Value': 0.0}, {u'VariableName': u'si_sys_NPS_ParkingLightsCommand', u'Valu...`
              - `MainLibrary.Exec` **Exec**
                - python:
                  ```python
                  self.Value = 2
                  ```
              - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
                - param `Time` (in=True out=True) = `0.5`
              - `Standard.LibraryLinkBlock` **RT_WriteVariables1** -> `BCM Common Library.RT_WriteVariables`
                - param `List` (in=True out=True) = `[{u'VariableName': u'si_sys_NPS_ParkingLightsCommand', u'Value': 0.0}]`
              - `Operation` **Operation**
            - `MainLibrary.IfThenElse` **ON(4)**
              - condition: `self.KeySts == "ON(4)"`
              - condition: `self.KeySts == "ON(4)"`
              - condition: `self.KeySts == "ON(4)"`
              - `Standard.LibraryLinkBlock` **RT_WriteVariables** -> `BCM Common Library.RT_WriteVariables`
                - param `List` (in=True out=True) = `[{u'VariableName': u'si_sys_TcSen_bTerm15_1', u'Value': 1.0}, {u'VariableName': u'si_sys_TcSen_bTerm15_2', u'Value': 1.0}, {u'VariableName': u'si_sys_TcSen_bTermS', u'Value': 1.0}, {u'VariableName': u'si_sys_NCM_EngineSts', u'Value': 0.0}, {u'VariableName': u'si_sys_NPS_ParkingLightsCommand', u'Valu...`
              - `MainLibrary.Exec` **Exec**
                - python:
                  ```python
                  self.Value = 4
                  ```
              - `Operation` **Operation**
            - `MainLibrary.IfThenElse` **CRANK(12)**
              - condition: `self.KeySts == "CRANK(12)"`
              - condition: `self.KeySts == "CRANK(12)"`
              - condition: `self.KeySts == "CRANK(12)"`
              - `Standard.LibraryLinkBlock` **RT_WriteVariables** -> `BCM Common Library.RT_WriteVariables`
                - param `List` (in=True out=True) = `[{u'VariableName': u'si_sys_TcSen_bTerm15_1', u'Value': 1.0}, {u'VariableName': u'si_sys_TcSen_bTerm15_2', u'Value': 1.0}, {u'VariableName': u'si_sys_TcSen_bTermS', u'Value': 1.0}, {u'VariableName': u'si_sys_NCM_EngineSts', u'Value': 2.0}, {u'VariableName': u'si_sys_NPS_ParkingLightsCommand', u'Valu...`
              - `MainLibrary.Exec` **Exec**
                - python:
                  ```python
                  self.Value = 12
                  ```
              - `Operation` **Operation**
          - `Standard.LibraryLinkBlock` **Read** -> `XIL API Convenience.Read`
            - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_B_CAN/RX/KeySts`
            - param `Value` (in=0 out=1) = `1L`
            - param `OfflineValue` (in=True out=False) = `1L`
          - `MainLibrary.Exec` **Exec**
            - python:
              ```python
              #print self.Int
              
              #print self.Value
              if self.Value == 1L:
                  self.S_State = "STOP(1)"
              elif self.Value == 2L:
                  self.S_State = "PARK(2)"
                  
              elif self.Value == 4L:
                  self.S_State = "ON(4)"
                  
              else: 
                  self.S_State = "CRANK(12)"
                  
              
              #print self.S_State
              
              self.Msg_2 = "Current Value is " + self.S_State
              ```
          - `Report.AddText` **AddText**
      - `MainLibrary.Exec` **Exec**
        - python:
          ```python
          if self.S_State == self.KeySts:
              self.Verdict = "Passed"
              #print "pass"
              self.Print_Result =  [[self.P_State, self.KeySts,self.S_State, 'Passed']]
              self.Color = [['black','black','black','black','black'],['black','blue','blue','green']]
              
          else:
              self.Verdict = "Failed"
              #print "fail"
              self.Print_Result =  [[self.P_State, self.KeySts,self.S_State,'Failed']]
              self.Color = [['black','black','black','black'],['black','blue','blue','red']]
          ```
      - `Report.AddTable` **AddTable**
      - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
        - attr: State=PrototypeInstance
        - param `Attributes` (in=True out=False) = `{}`
