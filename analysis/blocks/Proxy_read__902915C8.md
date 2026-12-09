# Proxy_read

Source: `902915C8-8D5B-4858-B70D-ED01857DF1CC.tbx`

- `MainLibrary.Serial` **Proxy_read**
  - condition: `self.Read_Response != 98 and self.Count < 5`
  - `MainLibrary.Serial` **Serial**
    - condition: `self.Read_Response != 98 and self.Count < 5`
    - param `Parameter` (in=True out=True) = `Double_Actuation`
    - param `Value` (in=True out=True) = `0`
    - param `Print_Result` (in=True out=True) = `[u'Double_Actuation', u'0', 1, 'Failed']`
    - param `Color` (in=True out=True) = `['black', 'blue', 'blue', 'red']`
    - param `Verdict` (in=True out=True) = `Failed`
    - param `Read_Response` (in=True out=True) = `0`
    - `MainLibrary.Serial` **Serial**
      - `Standard.LibraryLinkBlock` **DirectExecuteHexService1** -> `ControlDesk Access.DirectExecuteHexService`
        - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
        - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
        - param `PDU` (in=1 out=0) = `[u'0x10', u'0x03']`
      - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
        - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
        - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
        - param `PDU` (in=1 out=0) = `[u'0x22', u'0x20', u'0x23']`
      - `Report.CreateSubreport` **Diagnostic_Response**
        - `Report.AddTable` **AddTable**
    - `MainLibrary.Serial` **Tuple_Index_soln1**
      - condition: `self.Read_Response != 98 and self.Count < 5`
      - param `Count` (in=True out=True) = `0`
      - `MainLibrary.Exec` **Tuple_Index_soln**
        - python:
          ```python
          config = Proxi_config[self.Parameter]
          
          start_byte = config['Start_Byte']
          stop_byte = config['Stop_Byte']
          start_bit = config['Start_Bit']
          stop_bit = config['Stop_Bit']
          
          x = self.ResultData
          y = x['Responses']
          y = y[0]
          Result_Data = y['RESPONSE_PDU'] # 258 bytes of data
          
          self.Read_Response = Result_Data[0]
          
          #print self.Read_Response
          
          
          
          
          
          
          ```
      - `MainLibrary.Exec` **Exec**
        - python:
          ```python
          self.Count = 0
          ```
      - `MainLibrary.While` **While**
        - condition: `self.Read_Response != 98 and self.Count < 5`
        - condition: `self.Read_Response != 98 and self.Count < 5`
        - `MainLibrary.Serial` **Serial1**
          - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
            - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
            - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
            - param `PDU` (in=1 out=0) = `[u'0x22', u'0x20', u'0x23']`
          - `Report.CreateSubreport` **Diagnostic_Response**
            - `Report.AddTable` **AddTable**
          - `MainLibrary.Exec` **Exec**
            - python:
              ```python
              self.Count = self.Count + 1
              print self.Count
              
              x = self.ResultData
              y = x['Responses']
              y = y[0]
              Result_Data = y['RESPONSE_PDU'] # 258 bytes of data
              
              self.Read_Response = Result_Data[0]
              
              #print self.Read_Response
              ```
    - `MainLibrary.Exec` **Exec**
      - python:
        ```python
        config = Proxi_config[self.Parameter]
        
        start_byte = config['Start_Byte']
        stop_byte = config['Stop_Byte']
        start_bit = config['Start_Bit']
        stop_bit = config['Stop_Bit']
        
        x = self.ResultData
        y = x['Responses']
        y = y[0]
        Result_Data = y['RESPONSE_PDU'] # 258 bytes of data 
        
        #print Result_Data
        
        #Proxi_Value = Result_Data[3:] ,255 bytes of data, just to verify
        #print Proxi_Value
        
        #Start of code
        
        i = 2
        start_byte = int(start_byte) + i
        stop_byte = int(stop_byte) + i
        
        #taking bytes to be evaluated
        Data = []
        
        i = (stop_byte - start_byte) + 1
        t = start_byte
        x = 1
        
        while x <= i:
            Data.append(Result_Data[t])
            x = x + 1
            t = t + 1
        
        #print "Data with in byte range"
        #print Data
        
        # generating mask
        
        for i in Data:
            Num_Of_Ones = int(stop_bit) - int(start_bit) + 1 #mask will have 0 to 8 ones
            #print Num_Of_Ones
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
            Mask = Pre_Mask << int(start_bit)
            #print "Masking value"
            #print Mask
            
            Result_After_Masking = i & Mask
            #print "Result after masking"
            #print Result_After_Masking
            
            Value_at_bit_range = Result_After_Masking >> int(start_bit)
            str1 = "value of " + self.Parameter + " is : " + str(Value_at_bit_range) 
            print str1
        
            
            
            if Value_at_bit_range == int(self.Value):#proxy_value_to_check->self.value
                #print "pass"
                self.Print_Result =  [[self.Parameter, self.Value, Value_at_bit_range, start_byte-2 , stop_byte-2 , start_bit , stop_bit , 'Passed']]
                self.Color = [['black','black','black','black','black','black','black','black'],['black','blue','blue','black','black','black','black','green']]
                self.Verdict = 'Passed'
                self.Message = 'The value of proxi parameter ' + self.Parameter + ' is ' + self.Value
            else:
                #print "fail"
                self.Print_Result =  [[self.Parameter, self.Value, Value_at_bit_range, start_byte-2 , stop_byte-2 , start_bit , stop_bit , 'Failed']]
                self.Color = [['black','black','black','black','black','black','black','black'],['black','blue','blue','black','black','black','black','red']]
                self.Verdict = 'Failed'
                self.Message = 'The value of proxi parameter ' + self.Parameter + ' is ' + str(Value_at_bit_range)
        
        
        
        
        
        
        
        
        ```
    - `Report.AddTable` **AddTable**
    - `MetaTemplate.Frame` **AddVerdict** -> `Test Builder.AddVerdict`
      - attr: State=PrototypeInstance
      - param `Attributes` (in=True out=False) = `{}`
