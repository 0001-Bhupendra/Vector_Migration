# Param_read

Source: `5296D7F1-8D99-4BFB-96D8-AD29038807E5.tbx`

- `MainLibrary.Serial` **Param_read**
  - condition: `self.Result == 98`
  - param `Value` (in=True out=True) = `0`
  - param `Exp_Response` (in=True out=True) = `Positive_Response`
  - param `Expected_NRC` (in=True out=True) = `0`
  - `MainLibrary.Serial` **Serial**
    - condition: `self.Result == 98`
    - param `Parameter` (in=True out=True) = `p_F126_Mirror_Heating_Value`
    - param `Value` (in=True out=True) = `0`
    - param `Request_PDU` (in=True out=True) = `[34, 1, 14]`
    - param `Print_Result` (in=True out=True) = `[[u'p_F150_T_Service_Activation', u'Positive', 'Positive', 320, 320, 'Passed']]`
    - param `Color` (in=True out=True) = `[['black', 'black', 'black', 'black', 'black', 'black'], ['black', 'blue', 'green', 'blue', 'green', 'green']]`
    - param `Verdict` (in=True out=True) = `Passed`
    - param `Message` (in=True out=True) = `The value of diagnostic parameter p_F150_T_Service_Activation is 320`
    - param `Actual_NRC` (in=True out=True) = `0x31`
    - param `Result` (in=True out=True) = `98`
    - `MainLibrary.ExecFile` **ExecFile**
      - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_P_param_Config.py`
    - `MainLibrary.Exec` **Exec1**
      - python:
        ```python
        config = P_param_config[self.Parameter]
        
        #print config
        
        self.Request_PDU = config['DID']
        
        PDU = []
        
        for x in self.Request_PDU:
            #print x
            y = int(x, 16)
            PDU.append(y)
            
        #print PDU
        
        self.Request_PDU = [34] + PDU
        
        #print self.Request_PDU
        
        
        ```
    - `Standard.LibraryLinkBlock` **Wait1** -> `BCM Common Library.Wait`
      - param `Time` (in=True out=True) = `1`
    - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
      - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
      - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
      - param `PDU` (in=1 out=0) = `['22', '20', '23']`
    - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
      - param `Time` (in=True out=True) = `2`
    - `MainLibrary.Serial` **Serial**
      - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
        - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
        - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
        - param `PDU` (in=1 out=0) = `['22', '20', '23']`
      - `Report.CreateSubreport` **Diagnostic_Response**
        - `Report.AddTable` **AddTable**
    - `MainLibrary.Exec` **Exec**
      - python:
        ```python
        config = P_param_config[self.Parameter]
        length = config['Size']
        
        x = self.ResultData
        y = x['Responses']
        y = y[0]
        Result_Data = y['RESPONSE_PDU']
        
        print Result_Data
        
        self.Result = Result_Data[0]
        Act_Response = ''
        Read_Value_List = []
        Read_Value = 0
        Read_Value_Hex = ''
        
        if self.Result == 98 :
            Read_Value_List = Result_Data[3:]
            for x in Read_Value_List:
                Read_Value_Hex += (hex(x)[2:])
            Read_Value = int(Read_Value_Hex, 16)
            Act_Response = 'Positive'
            if Read_Value == self.Value :
                #print "pass" 
                #fffsffs
                self.Print_Result =  [[self.Parameter, self.Exp_Response , Act_Response , self.Value, Read_Value , 'Passed']]
                self.Color = [['black','black','black','black','black','black'],['black','blue','green','blue','green','green']]
                self.Verdict = 'Passed'
                self.Message = 'The value of diagnostic parameter ' + self.Parameter + ' is ' + str(self.Value)
            else:
                #print "fail"
                self.Print_Result =  [[self.Parameter, self.Exp_Response , Act_Response , self.Value, Read_Value , 'Failed']]
                self.Color = [['black','black','black','black','black','black'],['black','blue','red','blue','red','red']]
                self.Verdict = 'Failed'
                self.Message = 'The value of proxi parameter ' + self.Parameter + ' is ' + str(Read_Value)
        else:
            self.Actual_NRC = hex(Result_Data[2])
            if self.Actual_NRC == hex(self.Expected_NRC):
                self.Print_Result =  [[self.Parameter, hex(self.Expected_NRC) , self.Actual_NRC , 'Passed']]
                self.Color = [['black','black','black','black'],['black','blue','blue','green']]
                self.Verdict = 'Passed'
                self.Message = 'The value of diagnostic parameter ' + self.Parameter + ' could not be read. NRC ' + self.Actual_NRC
            else:
                self.Print_Result =  [[self.Parameter, hex(self.Expected_NRC) , self.Actual_NRC , 'Failed']]
                self.Color = [['black','black','black','black'],['black','blue','blue','red']]
                self.Verdict = 'Failed'
                self.Message = 'The value of diagnostic parameter ' + self.Parameter + ' could not be read. NRC ' + self.Actual_NRC
        
        
        
        
        
        
        ```
    - `MainLibrary.IfThenElse` **IfThenElse**
      - condition: `self.Result == 98`
      - condition: `self.Result == 98`
      - condition: `self.Result == 98`
      - `Report.AddTable` **AddTable**
      - `Report.AddTable` **AddTable**
    - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
      - attr: State=PrototypeInstance
      - param `Attributes` (in=True out=False) = `{}`
