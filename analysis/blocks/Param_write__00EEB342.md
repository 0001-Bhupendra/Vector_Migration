# Param_write

Source: `00EEB342-6F0F-40A9-B270-6E2DA74B91B2.tbx`

- `MainLibrary.Serial` **Param_write**
  - condition: `self.KeySts_Value == 4`
  - condition: `self.Flag == 1`
  - condition: `self.Flag == 1`
  - param `Value` (in=True out=True) = `0`
  - param `Exp_Response` (in=True out=True) = `Positive_Response`
  - param `Expected_NRC` (in=True out=True) = `49`
  - `MainLibrary.Serial` **Serial1**
    - condition: `self.KeySts_Value == 4`
    - condition: `self.Flag == 1`
    - condition: `self.Flag == 1`
    - param `Parameter` (in=True out=True) = `p_F126_Mirror_Heating_Value`
    - param `Value` (in=True out=True) = `0`
    - param `Request_PDU` (in=True out=True) = `[34, 2, 16]`
    - param `Print_Result` (in=True out=True) = `[[u'p_301_Np', u'1', 1, 'Passed']]`
    - param `Color` (in=True out=True) = `[['black', 'black', 'black', 'black'], ['black', 'blue', 'blue', 'green']]`
    - param `Verdict` (in=True out=True) = `Passed`
    - param `Message` (in=True out=True) = `The value of diagnostic parameter p_301_Np is 1`
    - param `NRC` (in=True out=True) = `0x31`
    - param `Actual_Response` (in=True out=True) = `Positive`
    - param `KeySts_Value` (in=True out=True) = `0`
    - `Standard.LibraryLinkBlock` **Read** -> `XIL API Convenience.Read`
      - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/STATUS_B_CAN/RX/KeySts`
      - param `Value` (in=0 out=1) = `None`
      - param `OfflineValue` (in=True out=False) = `None`
    - `MainLibrary.Exec` **Exec1**
      - python:
        ```python
        if self.KeySts_Value == 1L:
            self.KeyState = "STOP(1)" 
        elif self.KeySts_Value == 2L:
            self.KeyState = "PARK(2)" 
            
        elif self.KeySts_Value == 4L:
            self.KeyState = "ON(4)"
            
        else: 
            self.KeyState = "CRANK(12)"
        ```
    - `MainLibrary.IfThenElse` **IfThenElse**
      - condition: `self.KeySts_Value == 4`
      - condition: `self.Flag == 1`
      - condition: `self.KeySts_Value == 4`
      - condition: `self.KeySts_Value == 4`
      - condition: `self.Flag == 1`
      - condition: `self.Flag == 1`
      - condition: `self.Flag == 1`
      - `Standard.LibraryLinkBlock` **Session_Control** -> `Project_Library_F175.Session_Control` **[DISABLED]**
        - param `Session` (in=True out=True) = `Extended_Session`
      - `MainLibrary.Serial` **Serial1**
        - condition: `self.Flag == 1`
        - param `Req_PDU` (in=True out=True) = `[46, 1, 14, 1, 224]`
        - param `Print_Result_Write` (in=True out=True) = `[[u'p_F150_T_Service_Activation', 480, u'Positive', 'Positive', 'Passed']]`
        - param `Color_Write` (in=True out=True) = `[['black', 'black', 'black', 'black', 'black'], ['black', 'blue', 'blue', 'green', 'green']]`
        - param `Verdict_Write` (in=True out=True) = `Passed`
        - param `Message_Write` (in=True out=True) = `The diagnostic parameter p_F150_T_Service_Activation is written to 480`
        - param `Flag` (in=True out=True) = `1`
        - `MainLibrary.Exec` **Exec1**
          - python:
            ```python
            config = P_param_config[self.Parameter]
            
            length = config['Size']
            p = self.Value
            Val_To_Write = self.Value
            Split_Bytes = []
            
            q = len(bin(abs(self.Value)))- 2
            
            r = 8*length
            
            if(q>r):
                length = length + 1
            
            for x in range (length*2):
                Split_Bytes.append(0) 
            
            #print Split_Bytes
            
            i = (length*2)-1
            Remainder = 0
            Temp = Val_To_Write
            
            while Temp!= 0 :
                Remainder = Temp%16
                Temp = Temp/16
                Split_Bytes[i] = Remainder
                i = i-1
                
            Split_Bytes_Hex = []
            
            for x in Split_Bytes:
                Split_Bytes_Hex.append(hex(x))
                
            #print Split_Bytes_Hex
            
            Values = []
            
            for x in Split_Bytes_Hex:
                Values.append(x[2 :])
                
            #print Values
            
            concat_List = []
            
            i = 0
            
            for x in range (length):
                h = Values[i] + Values[i+1]
                concat_List.append(h)
                i=i+2
                
            #print concat_List
            
            
            self.Req_PDU = config['DID'] + concat_List
            
            PDU = []
            
            for x in self.Req_PDU:
                #print x
                y = int(x, 16)
                PDU.append(y)
                
            #print PDU
            
            self.Req_PDU = [46] + PDU 
            
            print self.Req_PDU
            ```
        - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
          - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
          - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
          - param `PDU` (in=1 out=0) = `[46, 1, 14, 1, 224]`
          - param `ResultData` (in=0 out=1) = `{}`
        - `Report.CreateSubreport` **Diagnostic_Response**
          - `Report.AddTable` **AddTable**
        - `MainLibrary.Exec` **Exec**
          - python:
            ```python
            x = self.ResultData
            y = x['Responses']
            y = y[0]
            Result_Data = y['RESPONSE_PDU']
             
            print Result_Data
            
            print self.Exp_Response
            
            Response = Result_Data[0]
            
            if Response == 110 and self.Exp_Response == 'Positive_Response' :
                print "Pass , 1 "
                self.Actual_Response = 'Positive'
                self.Print_Result_Write =  [[self.Parameter, self.Value, self.Exp_Response , self.Actual_Response, 'Passed']]
                self.Color_Write = [['black','black','black','black','black'],['black','blue','blue','green','green']]
                self.Verdict_Write = 'Passed'
                self.Message_Write = 'The diagnostic parameter ' + self.Parameter + ' is written to ' + str(self.Value)
                self.Flag = 1
            elif Response == 110 and self.Exp_Response == 'Negative_Response':
                self.Actual_Response = 'Positive'
                print "fail , 2"
                self.Print_Result_Write =  [[self.Parameter, self.Value, self.Exp_Response , self.Actual_Response , 'Failed']]
                self.Color_Write = [['black','black','black','black','black'],['black','blue','blue','red','red']]
                self.Verdict_Write = 'Failed'
                self.Message_Write = 'The diagnostice parameter write of ' + self.Parameter + ' is successful'
                self.Flag = 1
            elif Response == 127 and self.Exp_Response == 'Negative_Response' :
                self.NRC = hex(Result_Data[2])
                if self.NRC == hex(self.Expected_NRC):
                    print "Pass , 3 "
                    self.Actual_Response = 'Negative'
                    self.Print_Result_Write =  [[self.Parameter, self.Value, self.Exp_Response , self.Actual_Response , hex(self.Expected_NRC) , self.NRC,'Passed']]
                    self.Color_Write = [['black','black','black','black','black','black'],['black','blue','blue','green','blue','green','green']]
                    self.Verdict_Write = 'Passed'
                    self.Message_Write = 'The diagnostic parameter ' + self.Parameter + ' is not written to ' + str(self.Value) + ' with NRC ' + self.NRC
                else:
                    print "Pass , 3_1 "
                    self.Actual_Response = 'Negative'
                    self.Print_Result_Write =  [[self.Parameter, self.Value, self.Exp_Response , self.Actual_Response , hex(self.Expected_NRC) , self.NRC ,'Failed']]
                    self.Color_Write = [['black','black','black','black','black','black'],['black','blue','blue','red','blue','red','red']]
                    self.Verdict_Write = 'Failed'
                    self.Message_Write = 'The diagnostic parameter ' + self.Parameter + ' is not written to ' + str(self.Value) + ' with NRC ' + self.NRC
            else:
                self.NRC = hex(Result_Data[2])
                print "fail , 4"
                self.Actual_Response = 'Negative'
                self.NRC = hex(Result_Data[2])
                self.Print_Result_Write =  [[self.Parameter, self.Value, self.Exp_Response , self.Actual_Response , hex(self.Expected_NRC) , self.NRC ,'Failed']]
                self.Color_Write = [['black','black','black','black','black','black'],['black','blue','blue','red','blue','red','red']]
                self.Verdict_Write = 'Failed'
                self.Message_Write = 'The diagnostice parameter write of ' + self.Parameter + ' is unsuccessful with NRC ' + self.NRC
            
            
            
            
            
            
            
            
            ```
        - `MainLibrary.IfThenElse` **IfThenElse**
          - condition: `self.Flag == 1`
          - condition: `self.Flag == 1`
          - condition: `self.Flag == 1`
          - `Report.AddTable` **AddTable**
          - `Report.AddTable` **AddTable**
        - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
          - attr: State=PrototypeInstance
          - param `Attributes` (in=True out=False) = `{}`
      - `Standard.LibraryLinkBlock` **sys_F040_KeySts2** -> `Project_Library_F175.sys_F040_KeySts`
        - param `KeySts` (in=True out=True) = `ON(4)`
      - `Standard.LibraryLinkBlock` **Session_Control** -> `Project_Library_F175.Session_Control`
        - param `Session` (in=True out=True) = `Extended_Session`
      - `MainLibrary.Serial` **Serial1**
        - condition: `self.Flag == 1`
        - param `Req_PDU` (in=True out=True) = `[46, 1, 14, 1, 224]`
        - param `Print_Result_Write` (in=True out=True) = `[[u'p_F150_T_Service_Activation', 480, u'Positive', 'Positive', 'Passed']]`
        - param `Color_Write` (in=True out=True) = `[['black', 'black', 'black', 'black', 'black'], ['black', 'blue', 'blue', 'green', 'green']]`
        - param `Verdict_Write` (in=True out=True) = `Passed`
        - param `Message_Write` (in=True out=True) = `The diagnostic parameter p_F150_T_Service_Activation is written to 480`
        - param `Flag` (in=True out=True) = `1`
        - `MainLibrary.Exec` **Exec1**
          - python:
            ```python
            config = P_param_config[self.Parameter]
            
            length = config['Size']
            p = self.Value
            Val_To_Write = self.Value
            Split_Bytes = []
            
            q = len(bin(abs(self.Value)))- 2
            
            r = 8*length
            
            if(q>r):
                length = length + 1
            
            for x in range (length*2):
                Split_Bytes.append(0) 
            
            #print Split_Bytes
            
            i = (length*2)-1
            Remainder = 0
            Temp = Val_To_Write
            
            while Temp!= 0 :
                Remainder = Temp%16
                Temp = Temp/16
                Split_Bytes[i] = Remainder
                i = i-1
                
            Split_Bytes_Hex = []
            
            for x in Split_Bytes:
                Split_Bytes_Hex.append(hex(x))
                
            #print Split_Bytes_Hex
            
            Values = []
            
            for x in Split_Bytes_Hex:
                Values.append(x[2 :])
                
            #print Values
            
            concat_List = []
            
            i = 0
            
            for x in range (length):
                h = Values[i] + Values[i+1]
                concat_List.append(h)
                i=i+2
                
            #print concat_List
            
            
            self.Req_PDU = config['DID'] + concat_List
            
            PDU = []
            
            for x in self.Req_PDU:
                #print x
                y = int(x, 16)
                PDU.append(y)
                
            #print PDU
            
            self.Req_PDU = [46] + PDU 
            
            print self.Req_PDU
            ```
        - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
          - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
          - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
          - param `PDU` (in=1 out=0) = `[46, 1, 14, 1, 224]`
          - param `ResultData` (in=0 out=1) = `{}`
        - `Report.CreateSubreport` **Diagnostic_Response**
          - `Report.AddTable` **AddTable**
        - `MainLibrary.Exec` **Exec**
          - python:
            ```python
            x = self.ResultData
            y = x['Responses']
            y = y[0]
            Result_Data = y['RESPONSE_PDU']
             
            print Result_Data
            
            print self.Exp_Response
            
            Response = Result_Data[0]
            
            if Response == 110 and self.Exp_Response == 'Positive_Response' :
                print "Pass , 1 "
                self.Actual_Response = 'Positive'
                self.Print_Result_Write =  [[self.Parameter, self.Value, self.Exp_Response , self.Actual_Response, 'Passed']]
                self.Color_Write = [['black','black','black','black','black'],['black','blue','blue','green','green']]
                self.Verdict_Write = 'Passed'
                self.Message_Write = 'The diagnostic parameter ' + self.Parameter + ' is written to ' + str(self.Value)
                self.Flag = 1
            elif Response == 110 and self.Exp_Response == 'Negative_Response':
                self.Actual_Response = 'Positive'
                print "fail , 2"
                self.Print_Result_Write =  [[self.Parameter, self.Value, self.Exp_Response , self.Actual_Response , 'Failed']]
                self.Color_Write = [['black','black','black','black','black'],['black','blue','blue','red','red']]
                self.Verdict_Write = 'Failed'
                self.Message_Write = 'The diagnostice parameter write of ' + self.Parameter + ' is successful'
                self.Flag = 1
            elif Response == 127 and self.Exp_Response == 'Negative_Response' :
                self.NRC = hex(Result_Data[2])
                if self.NRC == hex(self.Expected_NRC):
                    print "Pass , 3 "
                    self.Actual_Response = 'Negative'
                    self.Print_Result_Write =  [[self.Parameter, self.Value, self.Exp_Response , self.Actual_Response , hex(self.Expected_NRC) , self.NRC,'Passed']]
                    self.Color_Write = [['black','black','black','black','black','black'],['black','blue','blue','green','blue','green','green']]
                    self.Verdict_Write = 'Passed'
                    self.Message_Write = 'The diagnostic parameter ' + self.Parameter + ' is not written to ' + str(self.Value) + ' with NRC ' + self.NRC
                else:
                    print "Pass , 3_1 "
                    self.Actual_Response = 'Negative'
                    self.Print_Result_Write =  [[self.Parameter, self.Value, self.Exp_Response , self.Actual_Response , hex(self.Expected_NRC) , self.NRC ,'Failed']]
                    self.Color_Write = [['black','black','black','black','black','black'],['black','blue','blue','red','blue','red','red']]
                    self.Verdict_Write = 'Failed'
                    self.Message_Write = 'The diagnostic parameter ' + self.Parameter + ' is not written to ' + str(self.Value) + ' with NRC ' + self.NRC
            else:
                self.NRC = hex(Result_Data[2])
                print "fail , 4"
                self.Actual_Response = 'Negative'
                self.NRC = hex(Result_Data[2])
                self.Print_Result_Write =  [[self.Parameter, self.Value, self.Exp_Response , self.Actual_Response , hex(self.Expected_NRC) , self.NRC ,'Failed']]
                self.Color_Write = [['black','black','black','black','black','black'],['black','blue','blue','red','blue','red','red']]
                self.Verdict_Write = 'Failed'
                self.Message_Write = 'The diagnostice parameter write of ' + self.Parameter + ' is unsuccessful with NRC ' + self.NRC
            
            
            
            
            
            
            
            
            ```
        - `MainLibrary.IfThenElse` **IfThenElse**
          - condition: `self.Flag == 1`
          - condition: `self.Flag == 1`
          - condition: `self.Flag == 1`
          - `Report.AddTable` **AddTable**
          - `Report.AddTable` **AddTable**
        - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
          - attr: State=PrototypeInstance
          - param `Attributes` (in=True out=False) = `{}`
      - `Standard.LibraryLinkBlock` **sys_F040_KeySts1** -> `Project_Library_F175.sys_F040_KeySts`
        - param `KeySts` (in=True out=True) = `ON(4)`
