# IO_Control

Source: `E4C34891-DEA1-4576-B882-C74D08CBE43F.tbx`

- `MainLibrary.Serial` **IO_Control**
  - `MainLibrary.Serial` **Serial**
    - param `Request_PDU` (in=True out=True) = `[47, 90, 41, 3, 0]`
    - param `Print_Result` (in=True out=True) = `[[u'p_F150_T_Service_Activation', u'Positive', 'Positive', 320, 320, 'Passed']]`
    - param `Color` (in=True out=True) = `[['black', 'black', 'black', 'black', 'black', 'black'], ['black', 'blue', 'green', 'blue', 'green', 'green']]`
    - param `Verdict` (in=True out=True) = `Passed`
    - param `Message` (in=True out=True) = `The value of diagnostic parameter p_F150_T_Service_Activation is 320`
    - `MainLibrary.ExecFile` **ExecFile**
      - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_IO_Control_Config.py`
    - `MainLibrary.Exec` **Exec1**
      - python:
        ```python
        config = IO_Control_config[self.Variable_Name]
        
        #print config
        
        self.Request_PDU = config['DID']
        ON_Value = int(config['Value_ON'])
        OFF_Value = int(config['Value_OFF'])
        
        print ON_Value
        
        PDU = []
        
        for x in self.Request_PDU:
            #print x
            y = int(x, 16)
            PDU.append(y)
            
        #print PDU
        
        if self.Value == "ON":
            self.Request_PDU = [47] + PDU + [03]+ [ON_Value]
        elif self.Value == "OFF":
            self.Request_PDU = [47] + PDU + [03] + [OFF_Value]
        else:
            self.Request_PDU = [47] + PDU + [00]
            
        print self.Request_PDU
        
        
        ```
    - `MainLibrary.Serial` **Serial**
      - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
        - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
        - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
        - param `PDU` (in=1 out=0) = `['22', '20', '23']`
      - `Report.CreateSubreport` **Diagnostic_Response**
        - `Report.AddTable` **AddTable**
    - `MainLibrary.Exec` **Exec2**
      - python:
        ```python
        print self.ResultData
        
        x = self.ResultData
        y = x['Responses']
        y = y[0]
        Result_Data_Tuple = y['RESPONSE_PDU']
        
        Result_Data = []
        
        for x in Result_Data_Tuple:
            Result_Data.append(x)
            
        print Result_Data
        
        if Result_Data[0] == 111 and self.Expected_Response == "Positive_Response":
            print "Pass"
            self.Print_Result =  [[self.Variable_Name, self.Value , self.Expected_Response , "Positive_Response" , 'Passed']]
            self.Color = [['black','black','black','black','black'],['black','black','blue','blue','green']]
            self.Verdict = 'Passed'
            self.Message = self.Variable_Name + ' is activated by IO control'
        elif Result_Data[0] == 127 and self.Expected_Response == "Negative_Response":
            print "Pass"
            self.Print_Result =  [[self.Variable_Name, self.Value, self.Expected_Response , "Negative_Response" , 'Passed']]
            self.Color = [['black','black','black','black','black'],['black','black','blue','blue','green']]
            self.Verdict = 'Passed'
            self.Message = self.Variable_Name + ' is not activated by IO control'
        elif Result_Data[0] == 111 and self.Expected_Response == "Negative_Response":
            print "Fail - IO control request succesful but expectation is negative"
            self.Print_Result =  [[self.Variable_Name, self.Value, self.Expected_Response , "Positive_Response" , 'Failed']]
            self.Color = [['black','black','black','black','black'],['black','black','blue','blue','red']]
            self.Verdict = 'Failed'
            self.Message = self.Variable_Name + ' is activated by IO control'
        else:
            print "Fail - IO control request unsuccessful but expectation is positive"
            self.Print_Result =  [[self.Variable_Name, self.Value, self.Expected_Response , "Negative_Response" , 'Failed']]
            self.Color = [['black','black','black','black','black'],['black','black','blue','blue','red']]
            self.Verdict = 'Failed'
            self.Message = self.Variable_Name + ' is not activated by IO control'
            
        
        
        ```
    - `Report.AddTable` **AddTable**
    - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
      - attr: State=PrototypeInstance
      - param `Attributes` (in=True out=False) = `{}`
