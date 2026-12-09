# Measure_Value

Source: `E58D6D84-1096-4FB9-AFA5-0695CCF48CCE.tbx`

- `MainLibrary.Serial` **Measure_Value**
  - param `Value` (in=True out=True) = `0`
  - `MainLibrary.Serial` **Serial**
    - param `Request_PDU` (in=True out=True) = `[34, 32, 1]`
    - param `Print_Result` (in=True out=True) = `[[u'Odometer', 0, 0, u'Positive_Response', 'Positive_Response', 'Passed']]`
    - param `Color` (in=True out=True) = `[['black', 'black', 'black', 'black', 'black', 'black'], ['black', 'black', 'blue', 'black', 'blue', 'green']]`
    - param `Verdict` (in=True out=True) = `Passed`
    - param `Message` (in=True out=True) = `Measurement Value of Odometer is as expected`
    - `MainLibrary.ExecFile` **ExecFile**
      - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_Measure_Value_Config.py`
    - `MainLibrary.Exec` **Exec1**
      - python:
        ```python
        config = Measure_Value_Config[self.Variable_Name]
        
        #print config
        
        self.Request_PDU = config['DID']
        
        PDU = []
        
        for x in self.Request_PDU:
            #print x
            y = int(x, 16)
            PDU.append(y)
            
        #print PDU
        
        self.Request_PDU = [34] + PDU
        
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
        
        Output_Data = []
        
        for x in Result_Data_Tuple:
            Output_Data.append(x)
            
        print Output_Data
        
        Data = Measure_Value_Config[self.Variable_Name]
        
        DID = Data["DID"]
        StartByte = int(Data["Start_Byte"], 16)+3
        StopByte = int(Data["Stop_Byte"], 16)+3
        StartBit = int(Data["Start_Bit"], 16)
        StopBit = int(Data["Stop_Bit"], 16)
        
        #print "StartByte " + str(StartByte)
        #print "StopByte " + str(StopByte)
        #print "StartBit " + str(StartBit)
        #print "StopBit " + str(StopBit)
        
        Output_Value = 0
        
        if Output_Data[0] == 98:
            if Data["Byte_Or_Bit"] == "Byte":
                if StartByte == StopByte:
                    Output_Value = Output_Data[StartByte]
                    print Output_Value
                elif StartByte != StopByte:
                    y = Output_Data[StartByte : StopByte+1]
                    print y
                    y_hex_1 = []
                    y_hex =[]
                    for x in y:
                        y_hex_1.append(hex(x))
                    for x in y_hex_1:
                        y_hex.append(x[2:])
                    print y_hex
                    Output_Value_Str = ''
                    for x in y_hex:
                        Output_Value_Str = Output_Value_Str + x
                    print Output_Value_Str
                    Output_Value = int(Output_Value_Str, 16)
                    print Output_Value
            else:
                Num_Of_Ones = StopBit-StartBit+1
                #print "Num_Of_Ones " + str(Num_Of_Ones)
                if Num_Of_Ones == 0:
                    Pre_Mask = 0x0
                elif Num_Of_Ones == 1:
                    Pre_Mask = 0x1
                elif Num_Of_Ones == 2:
                    Pre_Mask = 0x3
                elif Num_Of_Ones == 3:
                    Pre_Mask = 0x7
                elif Num_Of_Ones == 4:
                    Pre_Mask = 0xF
                elif Num_Of_Ones == 5:
                    Pre_Mask = 0x1F
                elif Num_Of_Ones == 6:
                    Pre_Mask = 0X3F
                elif Num_Of_Ones == 7:
                    Pre_Mask = 0x7F
                else:
                    Pre_Mask = 0xFF
                #print "Pre_Mask " + str(Pre_Mask)
                Mask = Pre_Mask << StartBit
                #print "Mask " + str(Mask)
                Masked_Output_Value = Output_Data[StartByte] & Mask
                Output_Value = Masked_Output_Value >> StartBit
                print 'Measured value of ' + self.Variable_Name + " is " + str(Output_Value)
        
        
        if Output_Data[0] == 98 and self.Value == Output_Value and self.Expected_Response == "Positive_Response":
            print "Pass"
            self.Print_Result =  [[self.Variable_Name, self.Value , Output_Value , self.Expected_Response , "Positive_Response" , 'Passed']]
            self.Color = [['black','black','black','black','black','black'],['black','black','blue','black','blue','green']]
            self.Verdict = 'Passed'
            self.Message = "Measurement Value of " + self.Variable_Name + " is as expected"
        elif Output_Data[0] == 98 and self.Value == Output_Value and self.Expected_Response == "Negative_Response":
            print "Fail"
            self.Print_Result =  [[self.Variable_Name, self.Value , Output_Value , self.Expected_Response , "Positive_Response" , 'Fail']]
            self.Color = [['black','black','black','black','black','black'],['black','black','blue','black','blue','red']]
            self.Verdict = 'Failed'
            self.Message = "Measurement Value of " + self.Variable_Name + " is as expected but expected response is wrong"
        elif Output_Data[0] == 98 and self.Value != Output_Value and self.Expected_Response == "Negative_Response":
            print "Fail"
            self.Print_Result =  [[self.Variable_Name, self.Value , Output_Value , self.Expected_Response , "Positive_Response" , 'Fail']]
            self.Color = [['black','black','black','black','black','black'],['black','black','blue','black','blue','red']]
            self.Verdict = 'Failed'
            self.Message = "Measurement Value of " + self.Variable_Name + " is not as expected"
        elif Output_Data[0] == 98 and self.Value != Output_Value and self.Expected_Response == "Positive_Response":
            print "Fail"
            self.Print_Result =  [[self.Variable_Name, self.Value , Output_Value , self.Expected_Response , "Positive_Response" , 'Fail']]
            self.Color = [['black','black','black','black','black','black'],['black','black','blue','black','blue','red']]
            self.Verdict = 'Failed'
            self.Message = "Measurement Value of " + self.Variable_Name + " is not as expected"
        elif Output_Data[0] == 127 and self.Expected_Response == "Negative_Response":
            print "Pass"
            self.Print_Result =  [[self.Variable_Name, self.Value , Output_Value , self.Expected_Response , "Negative_Response" , 'Pass']]
            self.Color = [['black','black','black','black','black','black'],['black','black','blue','black','blue','green']]
            self.Verdict = 'Passed'
            self.Message = "Reading measurement value of " + self.Variable_Name + " is not possible"
        elif Output_Data[0] == 127 and self.Expected_Response == "Positive_Response":
            print "Fail"
            self.Print_Result =  [[self.Variable_Name, self.Value , Output_Value , self.Expected_Response , "Negative_Response" , 'Fail']]
            self.Color = [['black','black','black','black','black','black'],['black','black','blue','black','blue','red']]
            self.Verdict = 'Failed'
            self.Message = "Reading measurement value of " + self.Variable_Name + " is not possible , but expected response is wrong"
        else:
            self.Message = "Reading measurement value unsuccessful"
            
        
        print self.Print_Result 
        print self.Message
        ```
    - `Report.AddTable` **AddTable**
    - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
      - attr: State=PrototypeInstance
      - param `Attributes` (in=True out=False) = `{}`
