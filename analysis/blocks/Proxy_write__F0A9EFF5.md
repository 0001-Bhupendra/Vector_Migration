# Proxy_write

Source: `F0A9EFF5-B140-4002-9B88-78CC10101407.tbx`

- `MainLibrary.Serial` **Proxy_write**
  - condition: `self.KeySts_Value == 4`
  - condition: `self.Read_Response != 98 and self.Count < 2`
  - condition: `self.Verdict == "Passed"`
  - condition: `self.Read_Response != 98 and self.Count < 2`
  - condition: `self.Verdict == "Passed"`
  - condition: `self.Read_Response != 98 and self.Count < 2`
  - condition: `self.Verdict == "Passed"`
  - param `Parameter` (in=True out=True) = `Proxy_write_Disabilita_Sollevatore_SS`
  - param `Value` (in=True out=True) = `1`
  - `MainLibrary.Serial` **Serial1**
    - condition: `self.KeySts_Value == 4`
    - condition: `self.Read_Response != 98 and self.Count < 2`
    - condition: `self.Verdict == "Passed"`
    - condition: `self.Read_Response != 98 and self.Count < 2`
    - condition: `self.Verdict == "Passed"`
    - condition: `self.Read_Response != 98 and self.Count < 2`
    - condition: `self.Verdict == "Passed"`
    - param `Parameter` (in=True out=True) = `Double_Actuation`
    - param `Print_Result` (in=True out=True) = `[[u'Double_Actuation', u'0', 1, 'Failed']]`
    - param `Color` (in=True out=True) = `[['black', 'black', 'black', 'black'], ['black', 'blue', 'blue', 'red']]`
    - param `Verdict` (in=True out=True) = `Failed`
    - param `Proxi_Value` (in=True out=True) = `(50, 51, 48, 55, 48, 49, 52, 49, 53, 56, 56, 36, 70, 57, 49, 50, 50, 49, 67, 32, 32, 32, 32, 9, 21, 223, 220, 41, 29, 2, 0, 127, 0, 4, 0, 0, 0, 0, 0, 26, 0, 217, 68, 32, 5, 2, 0, 0, 0, 4, 0, 0, 0, 0, 0, 28, 0, 148, 41, 28, 199, 46, 25, 22, 169, 0, 78, 163, 214, 5, 0, 0, 0, 0, 0, 0, 23, 216, 106, 137...`
    - param `Proxi_Write_Data` (in=True out=True) = `['46', '32', '35', '50', '51', '48', '55', '48', '49', '52', '55', '56', '57', '53', '36', '70', '57', '49', '50', '50', '49', '67', '32', '32', '32', '32', '9', '21', '223', '220', '41', '29', '2', '0', '127', '0', '4', '0', '0', '0', '0', '0', '26', '0', '217', '68', '32', '5', '2', '0', '0', '0',...`
    - param `Read_Response` (in=True out=True) = `0`
    - param `Float` (in=True out=True) = `0.0`
    - param `KeySts_Value` (in=True out=True) = `0`
    - `MainLibrary.Serial` **KeySts**
      - condition: `self.KeySts_Value == 4`
      - condition: `self.Read_Response != 98 and self.Count < 2`
      - condition: `self.Verdict == "Passed"`
      - condition: `self.Read_Response != 98 and self.Count < 2`
      - condition: `self.Verdict == "Passed"`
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
        - condition: `self.Read_Response != 98 and self.Count < 2`
        - condition: `self.Verdict == "Passed"`
        - condition: `self.KeySts_Value == 4`
        - condition: `self.KeySts_Value == 4`
        - condition: `self.Read_Response != 98 and self.Count < 2`
        - condition: `self.Verdict == "Passed"`
        - condition: `self.Read_Response != 98 and self.Count < 2`
        - condition: `self.Verdict == "Passed"`
        - condition: `self.Read_Response != 98 and self.Count < 2`
        - condition: `self.Verdict == "Passed"`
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
          - condition: `self.Read_Response != 98 and self.Count < 2`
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
            - condition: `self.Read_Response != 98 and self.Count < 2`
            - condition: `self.Read_Response != 98 and self.Count < 2`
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
            
            self.Proxi_Value = Result_Data[3:] # data for write operation, 255 bytes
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
                #print "value at bit range is"
                #print Value_at_bit_range
                
                if Value_at_bit_range == int(self.Value):#proxy_value_to_check->self.value
                    #print "pass"
                    self.Print_Result =  [[self.Parameter, self.Value, Value_at_bit_range, start_byte-2 , stop_byte-2 , start_bit , stop_bit , 'Passed']]
                    self.Color = [['black','black','black','black','black','black','black','black'],['black','blue','blue','black','black','black','black','green']]
                    self.Verdict = 'Passed'
                else:
                    #print "fail"
                    self.Print_Result =  [[self.Parameter, self.Value, Value_at_bit_range, start_byte-2 , stop_byte-2 , start_bit , stop_bit , 'Failed']]
                    self.Color = [['black','black','black','black','black','black','black','black'],['black','blue','blue','black','black','black','black','red']]
                    self.Verdict = 'Failed'
            
            
            
            
            
            
            
            
            
            ```
        - `MainLibrary.IfThenElse` **IfThenElse**
          - condition: `self.Verdict == "Passed"`
          - condition: `self.Verdict == "Passed"`
          - condition: `self.Verdict == "Passed"`
          - `Report.AddTable` **AddTable**
          - `MetaTemplate.Frame` **AddVerdict** -> `Test Builder.AddVerdict`
            - attr: State=PrototypeInstance
            - param `Attributes` (in=True out=False) = `{}`
            - param `Message` (in=True out=False) = `Proxi was already at requested value`
          - `MainLibrary.Exec` **Exec**
            - python:
              ```python
              #print self.Proxi_Value
              
              #convert tuple to list
              
              Proxi_Value = ()
              Proxi_Value = self.Proxi_Value
              
              Proxi_Value_List = []
              
              for x in Proxi_Value:
                  Proxi_Value_List.append(x)
              
              #print Proxi_Value_List
              
              #test data
              start_byte = int(config['Start_Byte'])
              stop_byte = int(config['Stop_Byte'])
              start_bit = int(config['Start_Bit'])
              stop_bit = int(config['Stop_Bit'])
              
              value = int(self.Value)
              
              #start of the code
              Data_to_change = Proxi_Value_List[start_byte-1]
              #print Data_to_change
              
              Num_Of_Ones = stop_bit - start_bit + 1 #mask will have 0 to 8 ones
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
                  
              Mask = Pre_Mask << start_bit
              #print "Masking value"
              #print Mask
              
              Neg_Mask = ~Mask
              #print Neg_Mask
              
              #make the bit in the range to 0
              Proxi_param_without_value = Data_to_change & Neg_Mask
              #print Proxi_param_without_value
              
              #get modified byte data
              New_Param_Value_Shifted = value << start_bit
              Modified_Data = Proxi_param_without_value | New_Param_Value_Shifted
              #print Modified_Data
              
              #replace the modified data into Proxi_Value_List
              Proxi_Value_List[start_byte-1] = Modified_Data
              #print Proxi_Value_List
              
              #Calculate CRC
              POLY = 0x8408
              i=0
              j = 0
              CRC_len = 230
              data = 0
              Calc_CRC = 0
              
              for i in range(0, CRC_len):
                  data = 0xff & Proxi_Value_List[25+i]
                  Calc_CRC = Calc_CRC ^ data
                  for j in range(0,8):
                      if Calc_CRC & 0x0001:
                          Calc_CRC = (Calc_CRC>>1)^POLY
                      else:
                          Calc_CRC>>=1
                          
              #print Calc_CRC
              
              #get ASCII for corresponding CRC digit
              
              CRC_byte = 6
              ASCII = [48,49,50,51,52,53,54,55,56,57]
              
              str_Calc_CRC = "% s" %Calc_CRC
              
              print str_Calc_CRC
              
              str_Calc_CRC_List = []
              
              for x in str_Calc_CRC:
                  str_Calc_CRC_List.append(x)
                  
              #print str_Calc_CRC_List
              
              str_Calc_CRC_List_ASCII = []
              
              for x in str_Calc_CRC_List:
                  str_Calc_CRC_List_ASCII.append(ASCII[int(x)])
              
              print str_Calc_CRC_List_ASCII
              
              ASCII_len = len(str_Calc_CRC_List_ASCII)
              
              #print (ASCII_len)
              
              while ASCII_len<5:
                  str_Calc_CRC_List_ASCII.insert(0,48)
                  ASCII_len = ASCII_len+1
                  
              print str_Calc_CRC_List_ASCII
              
              for x in str_Calc_CRC_List_ASCII:
                  Proxi_Value_List[CRC_byte] = x
                  #print Proxi_Value_List[CRC_byte]
                  CRC_byte = CRC_byte + 1
              
              #print Proxi_Value_List
              
              #generate data to write after appending with DID and write service
              
              DID = [46,32,35]
              
              Proxi_Value_To_Write = DID + Proxi_Value_List
              #print Proxi_Value_To_Write
              
              #Convert data in list to string type
              
              i = 0
              
              for x in Proxi_Value_To_Write:
                  x = str(x)
                  Proxi_Value_To_Write[i] = x
                  i = i + 1
                  
              #print Proxi_Value_To_Write
              
              self.Proxi_Write_Data = Proxi_Value_To_Write
              ```
          - `Standard.LibraryLinkBlock` **DirectExecuteHexService1** -> `ControlDesk Access.DirectExecuteHexService`
            - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
            - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
            - param `PDU` (in=1 out=0) = `[u'0x10', u'0x03']`
          - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait` **[DISABLED]**
            - param `Time` (in=True out=True) = `2.0`
          - `MainLibrary.Serial` **Serial**
            - param `Print_Res_Aft_Proxi_write` (in=True out=True) = `[[u'Double_Actuation', u'0', 'write successful', 'Passed']]`
            - param `Print_Color_Aft_Proxi_write` (in=True out=True) = `[['black', 'black', 'black', 'black'], ['black', 'blue', 'green', 'green']]`
            - param `Verdict_Aft_Proxi_write` (in=True out=True) = `Passed`
            - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
              - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
              - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
              - param `PDU` (in=1 out=0) = `[u'0x22', u'0x20', u'0x23']`
            - `MainLibrary.Exec` **Exec**
              - python:
                ```python
                x = self.Result_Data_Proxi_Write
                y = x['Responses']
                y = y[0]
                Response_State = y['RESPONSE_PDU']
                
                print 'Response_State ' + str(Response_State[0])
                
                if Response_State[0] == 110 :
                    #print "pass"
                    self.Print_Res_Aft_Proxi_write=  [[self.Parameter, self.Value, 'write successful', start_byte , stop_byte , start_bit , stop_bit ,'Passed']]
                    self.Print_Color_Aft_Proxi_write = [['black','black','black','black','black','black','black','black'],['black','blue','green','black','black','black','black','green']]
                    self.Verdict_Aft_Proxi_write = 'Passed'
                    self.Message = self.Parameter + " proxi parameter is written with value " + self.Value
                else:
                    #print "fail"
                    self.Print_Res_Aft_Proxi_write =  [[self.Parameter, self.Value, 'write unsuccessful', start_byte-2 , stop_byte-2 , start_bit , stop_bit ,'Failed']]
                    self.Print_Color_Aft_Proxi_write = [['black','black','black','black','black','black','black','black'],['black','blue','red','black','black','black','black','red']]
                    self.Verdict_Aft_Proxi_write = 'Failed'
                    self.Message = self.Parameter + "proxi parameter write is unsuccessful"
                
                
                
                
                
                
                
                
                
                ```
            - `Report.AddTable` **AddTable**
            - `MetaTemplate.Frame` **AddVerdict** -> `Test Builder.AddVerdict`
              - attr: State=PrototypeInstance
              - param `Attributes` (in=True out=False) = `{}`
            - `Standard.LibraryLinkBlock` **DirectExecuteHexService1** -> `ControlDesk Access.DirectExecuteHexService` **[DISABLED]**
              - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
              - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
              - param `PDU` (in=1 out=0) = `[u'0x11', u'0x01']`
            - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait` **[DISABLED]**
              - param `Time` (in=True out=True) = `2.0`
        - `Standard.LibraryLinkBlock` **sys_F040_KeySts2** -> `Project_Library_F175.sys_F040_KeySts`
          - param `KeySts` (in=True out=True) = `ON(4)`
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
          - condition: `self.Read_Response != 98 and self.Count < 2`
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
            - condition: `self.Read_Response != 98 and self.Count < 2`
            - condition: `self.Read_Response != 98 and self.Count < 2`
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
            
            self.Proxi_Value = Result_Data[3:] # data for write operation, 255 bytes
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
                #print "value at bit range is"
                #print Value_at_bit_range
                
                if Value_at_bit_range == int(self.Value):#proxy_value_to_check->self.value
                    #print "pass"
                    self.Print_Result =  [[self.Parameter, self.Value, Value_at_bit_range, start_byte-2 , stop_byte-2 , start_bit , stop_bit , 'Passed']]
                    self.Color = [['black','black','black','black','black','black','black','black'],['black','blue','blue','black','black','black','black','green']]
                    self.Verdict = 'Passed'
                else:
                    #print "fail"
                    self.Print_Result =  [[self.Parameter, self.Value, Value_at_bit_range, start_byte-2 , stop_byte-2 , start_bit , stop_bit , 'Failed']]
                    self.Color = [['black','black','black','black','black','black','black','black'],['black','blue','blue','black','black','black','black','red']]
                    self.Verdict = 'Failed'
            
            
            
            
            
            
            
            
            
            ```
        - `MainLibrary.IfThenElse` **IfThenElse**
          - condition: `self.Verdict == "Passed"`
          - condition: `self.Verdict == "Passed"`
          - condition: `self.Verdict == "Passed"`
          - `Report.AddTable` **AddTable**
          - `MetaTemplate.Frame` **AddVerdict** -> `Test Builder.AddVerdict`
            - attr: State=PrototypeInstance
            - param `Attributes` (in=True out=False) = `{}`
            - param `Message` (in=True out=False) = `Proxi was already at requested value`
          - `MainLibrary.Exec` **Exec**
            - python:
              ```python
              #print self.Proxi_Value
              
              #convert tuple to list
              
              Proxi_Value = ()
              Proxi_Value = self.Proxi_Value
              
              Proxi_Value_List = []
              
              for x in Proxi_Value:
                  Proxi_Value_List.append(x)
              
              #print Proxi_Value_List
              
              #test data
              start_byte = int(config['Start_Byte'])
              stop_byte = int(config['Stop_Byte'])
              start_bit = int(config['Start_Bit'])
              stop_bit = int(config['Stop_Bit'])
              
              value = int(self.Value)
              
              #start of the code
              Data_to_change = Proxi_Value_List[start_byte-1]
              #print Data_to_change
              
              Num_Of_Ones = stop_bit - start_bit + 1 #mask will have 0 to 8 ones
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
                  
              Mask = Pre_Mask << start_bit
              #print "Masking value"
              #print Mask
              
              Neg_Mask = ~Mask
              #print Neg_Mask
              
              #make the bit in the range to 0
              Proxi_param_without_value = Data_to_change & Neg_Mask
              #print Proxi_param_without_value
              
              #get modified byte data
              New_Param_Value_Shifted = value << start_bit
              Modified_Data = Proxi_param_without_value | New_Param_Value_Shifted
              #print Modified_Data
              
              #replace the modified data into Proxi_Value_List
              Proxi_Value_List[start_byte-1] = Modified_Data
              #print Proxi_Value_List
              
              #Calculate CRC
              POLY = 0x8408
              i=0
              j = 0
              CRC_len = 230
              data = 0
              Calc_CRC = 0
              
              for i in range(0, CRC_len):
                  data = 0xff & Proxi_Value_List[25+i]
                  Calc_CRC = Calc_CRC ^ data
                  for j in range(0,8):
                      if Calc_CRC & 0x0001:
                          Calc_CRC = (Calc_CRC>>1)^POLY
                      else:
                          Calc_CRC>>=1
                          
              #print Calc_CRC
              
              #get ASCII for corresponding CRC digit
              
              CRC_byte = 6
              ASCII = [48,49,50,51,52,53,54,55,56,57]
              
              str_Calc_CRC = "% s" %Calc_CRC
              
              print str_Calc_CRC
              
              str_Calc_CRC_List = []
              
              for x in str_Calc_CRC:
                  str_Calc_CRC_List.append(x)
                  
              #print str_Calc_CRC_List
              
              str_Calc_CRC_List_ASCII = []
              
              for x in str_Calc_CRC_List:
                  str_Calc_CRC_List_ASCII.append(ASCII[int(x)])
              
              print str_Calc_CRC_List_ASCII
              
              ASCII_len = len(str_Calc_CRC_List_ASCII)
              
              #print (ASCII_len)
              
              while ASCII_len<5:
                  str_Calc_CRC_List_ASCII.insert(0,48)
                  ASCII_len = ASCII_len+1
                  
              print str_Calc_CRC_List_ASCII
              
              for x in str_Calc_CRC_List_ASCII:
                  Proxi_Value_List[CRC_byte] = x
                  #print Proxi_Value_List[CRC_byte]
                  CRC_byte = CRC_byte + 1
              
              #print Proxi_Value_List
              
              #generate data to write after appending with DID and write service
              
              DID = [46,32,35]
              
              Proxi_Value_To_Write = DID + Proxi_Value_List
              #print Proxi_Value_To_Write
              
              #Convert data in list to string type
              
              i = 0
              
              for x in Proxi_Value_To_Write:
                  x = str(x)
                  Proxi_Value_To_Write[i] = x
                  i = i + 1
                  
              #print Proxi_Value_To_Write
              
              self.Proxi_Write_Data = Proxi_Value_To_Write
              ```
          - `Standard.LibraryLinkBlock` **DirectExecuteHexService1** -> `ControlDesk Access.DirectExecuteHexService`
            - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
            - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
            - param `PDU` (in=1 out=0) = `[u'0x10', u'0x03']`
          - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait` **[DISABLED]**
            - param `Time` (in=True out=True) = `2.0`
          - `MainLibrary.Serial` **Serial**
            - param `Print_Res_Aft_Proxi_write` (in=True out=True) = `[[u'Double_Actuation', u'0', 'write successful', 'Passed']]`
            - param `Print_Color_Aft_Proxi_write` (in=True out=True) = `[['black', 'black', 'black', 'black'], ['black', 'blue', 'green', 'green']]`
            - param `Verdict_Aft_Proxi_write` (in=True out=True) = `Passed`
            - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
              - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
              - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
              - param `PDU` (in=1 out=0) = `[u'0x22', u'0x20', u'0x23']`
            - `MainLibrary.Exec` **Exec**
              - python:
                ```python
                x = self.Result_Data_Proxi_Write
                y = x['Responses']
                y = y[0]
                Response_State = y['RESPONSE_PDU']
                
                print 'Response_State ' + str(Response_State[0])
                
                if Response_State[0] == 110 :
                    #print "pass"
                    self.Print_Res_Aft_Proxi_write=  [[self.Parameter, self.Value, 'write successful', start_byte , stop_byte , start_bit , stop_bit ,'Passed']]
                    self.Print_Color_Aft_Proxi_write = [['black','black','black','black','black','black','black','black'],['black','blue','green','black','black','black','black','green']]
                    self.Verdict_Aft_Proxi_write = 'Passed'
                    self.Message = self.Parameter + " proxi parameter is written with value " + self.Value
                else:
                    #print "fail"
                    self.Print_Res_Aft_Proxi_write =  [[self.Parameter, self.Value, 'write unsuccessful', start_byte-2 , stop_byte-2 , start_bit , stop_bit ,'Failed']]
                    self.Print_Color_Aft_Proxi_write = [['black','black','black','black','black','black','black','black'],['black','blue','red','black','black','black','black','red']]
                    self.Verdict_Aft_Proxi_write = 'Failed'
                    self.Message = self.Parameter + "proxi parameter write is unsuccessful"
                
                
                
                
                
                
                
                
                
                ```
            - `Report.AddTable` **AddTable**
            - `MetaTemplate.Frame` **AddVerdict** -> `Test Builder.AddVerdict`
              - attr: State=PrototypeInstance
              - param `Attributes` (in=True out=False) = `{}`
            - `Standard.LibraryLinkBlock` **DirectExecuteHexService1** -> `ControlDesk Access.DirectExecuteHexService` **[DISABLED]**
              - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
              - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
              - param `PDU` (in=1 out=0) = `[u'0x11', u'0x01']`
            - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait` **[DISABLED]**
              - param `Time` (in=True out=True) = `2.0`
        - `Standard.LibraryLinkBlock` **sys_F040_KeySts1** -> `Project_Library_F175.sys_F040_KeySts`
          - param `KeySts` (in=True out=True) = `ON(4)`
    - `MainLibrary.Serial` **Old_Logic** **[DISABLED]**
      - condition: `self.Read_Response != 98 and self.Count < 2`
      - condition: `self.Verdict == "Passed"`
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
        - condition: `self.Read_Response != 98 and self.Count < 2`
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
          - condition: `self.Read_Response != 98 and self.Count < 2`
          - condition: `self.Read_Response != 98 and self.Count < 2`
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
          
          self.Proxi_Value = Result_Data[3:] # data for write operation, 255 bytes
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
              #print "value at bit range is"
              #print Value_at_bit_range
              
              if Value_at_bit_range == int(self.Value):#proxy_value_to_check->self.value
                  #print "pass"
                  self.Print_Result =  [[self.Parameter, self.Value, Value_at_bit_range, start_byte-2 , stop_byte-2 , start_bit , stop_bit , 'Passed']]
                  self.Color = [['black','black','black','black','black','black','black','black'],['black','blue','blue','black','black','black','black','green']]
                  self.Verdict = 'Passed'
              else:
                  #print "fail"
                  self.Print_Result =  [[self.Parameter, self.Value, Value_at_bit_range, start_byte-2 , stop_byte-2 , start_bit , stop_bit , 'Failed']]
                  self.Color = [['black','black','black','black','black','black','black','black'],['black','blue','blue','black','black','black','black','red']]
                  self.Verdict = 'Failed'
          
          
          
          
          
          
          
          
          
          ```
      - `MainLibrary.IfThenElse` **IfThenElse**
        - condition: `self.Verdict == "Passed"`
        - condition: `self.Verdict == "Passed"`
        - condition: `self.Verdict == "Passed"`
        - `Report.AddTable` **AddTable**
        - `MetaTemplate.Frame` **AddVerdict** -> `Test Builder.AddVerdict`
          - attr: State=PrototypeInstance
          - param `Attributes` (in=True out=False) = `{}`
          - param `Message` (in=True out=False) = `Proxi was already at requested value`
        - `MainLibrary.Exec` **Exec**
          - python:
            ```python
            #print self.Proxi_Value
            
            #convert tuple to list
            
            Proxi_Value = ()
            Proxi_Value = self.Proxi_Value
            
            Proxi_Value_List = []
            
            for x in Proxi_Value:
                Proxi_Value_List.append(x)
            
            #print Proxi_Value_List
            
            #test data
            start_byte = int(config['Start_Byte'])
            stop_byte = int(config['Stop_Byte'])
            start_bit = int(config['Start_Bit'])
            stop_bit = int(config['Stop_Bit'])
            
            value = int(self.Value)
            
            #start of the code
            Data_to_change = Proxi_Value_List[start_byte-1]
            #print Data_to_change
            
            Num_Of_Ones = stop_bit - start_bit + 1 #mask will have 0 to 8 ones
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
                
            Mask = Pre_Mask << start_bit
            #print "Masking value"
            #print Mask
            
            Neg_Mask = ~Mask
            #print Neg_Mask
            
            #make the bit in the range to 0
            Proxi_param_without_value = Data_to_change & Neg_Mask
            #print Proxi_param_without_value
            
            #get modified byte data
            New_Param_Value_Shifted = value << start_bit
            Modified_Data = Proxi_param_without_value | New_Param_Value_Shifted
            #print Modified_Data
            
            #replace the modified data into Proxi_Value_List
            Proxi_Value_List[start_byte-1] = Modified_Data
            #print Proxi_Value_List
            
            #Calculate CRC
            POLY = 0x8408
            i=0
            j = 0
            CRC_len = 230
            data = 0
            Calc_CRC = 0
            
            for i in range(0, CRC_len):
                data = 0xff & Proxi_Value_List[25+i]
                Calc_CRC = Calc_CRC ^ data
                for j in range(0,8):
                    if Calc_CRC & 0x0001:
                        Calc_CRC = (Calc_CRC>>1)^POLY
                    else:
                        Calc_CRC>>=1
                        
            #print Calc_CRC
            
            #get ASCII for corresponding CRC digit
            
            CRC_byte = 6
            ASCII = [48,49,50,51,52,53,54,55,56,57]
            
            str_Calc_CRC = "% s" %Calc_CRC
            
            print str_Calc_CRC
            
            str_Calc_CRC_List = []
            
            for x in str_Calc_CRC:
                str_Calc_CRC_List.append(x)
                
            #print str_Calc_CRC_List
            
            str_Calc_CRC_List_ASCII = []
            
            for x in str_Calc_CRC_List:
                str_Calc_CRC_List_ASCII.append(ASCII[int(x)])
            
            print str_Calc_CRC_List_ASCII
            
            ASCII_len = len(str_Calc_CRC_List_ASCII)
            
            #print (ASCII_len)
            
            while ASCII_len<5:
                str_Calc_CRC_List_ASCII.insert(0,48)
                ASCII_len = ASCII_len+1
                
            print str_Calc_CRC_List_ASCII
            
            for x in str_Calc_CRC_List_ASCII:
                Proxi_Value_List[CRC_byte] = x
                #print Proxi_Value_List[CRC_byte]
                CRC_byte = CRC_byte + 1
            
            #print Proxi_Value_List
            
            #generate data to write after appending with DID and write service
            
            DID = [46,32,35]
            
            Proxi_Value_To_Write = DID + Proxi_Value_List
            #print Proxi_Value_To_Write
            
            #Convert data in list to string type
            
            i = 0
            
            for x in Proxi_Value_To_Write:
                x = str(x)
                Proxi_Value_To_Write[i] = x
                i = i + 1
                
            #print Proxi_Value_To_Write
            
            self.Proxi_Write_Data = Proxi_Value_To_Write
            ```
        - `Standard.LibraryLinkBlock` **DirectExecuteHexService1** -> `ControlDesk Access.DirectExecuteHexService`
          - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
          - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
          - param `PDU` (in=1 out=0) = `[u'0x10', u'0x03']`
        - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait` **[DISABLED]**
          - param `Time` (in=True out=True) = `2.0`
        - `MainLibrary.Serial` **Serial**
          - param `Print_Res_Aft_Proxi_write` (in=True out=True) = `[[u'Double_Actuation', u'0', 'write successful', 'Passed']]`
          - param `Print_Color_Aft_Proxi_write` (in=True out=True) = `[['black', 'black', 'black', 'black'], ['black', 'blue', 'green', 'green']]`
          - param `Verdict_Aft_Proxi_write` (in=True out=True) = `Passed`
          - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
            - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
            - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
            - param `PDU` (in=1 out=0) = `[u'0x22', u'0x20', u'0x23']`
          - `MainLibrary.Exec` **Exec**
            - python:
              ```python
              x = self.Result_Data_Proxi_Write
              y = x['Responses']
              y = y[0]
              Response_State = y['RESPONSE_PDU']
              
              print 'Response_State ' + str(Response_State[0])
              
              if Response_State[0] == 110 :
                  #print "pass"
                  self.Print_Res_Aft_Proxi_write=  [[self.Parameter, self.Value, 'write successful', start_byte , stop_byte , start_bit , stop_bit ,'Passed']]
                  self.Print_Color_Aft_Proxi_write = [['black','black','black','black','black','black','black','black'],['black','blue','green','black','black','black','black','green']]
                  self.Verdict_Aft_Proxi_write = 'Passed'
                  self.Message = self.Parameter + " proxi parameter is written with value " + self.Value
              else:
                  #print "fail"
                  self.Print_Res_Aft_Proxi_write =  [[self.Parameter, self.Value, 'write unsuccessful', start_byte-2 , stop_byte-2 , start_bit , stop_bit ,'Failed']]
                  self.Print_Color_Aft_Proxi_write = [['black','black','black','black','black','black','black','black'],['black','blue','red','black','black','black','black','red']]
                  self.Verdict_Aft_Proxi_write = 'Failed'
                  self.Message = self.Parameter + "proxi parameter write is unsuccessful"
              
              
              
              
              
              
              
              
              
              ```
          - `Report.AddTable` **AddTable**
          - `MetaTemplate.Frame` **AddVerdict** -> `Test Builder.AddVerdict`
            - attr: State=PrototypeInstance
            - param `Attributes` (in=True out=False) = `{}`
          - `Standard.LibraryLinkBlock` **DirectExecuteHexService1** -> `ControlDesk Access.DirectExecuteHexService` **[DISABLED]**
            - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
            - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
            - param `PDU` (in=1 out=0) = `[u'0x11', u'0x01']`
          - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait` **[DISABLED]**
            - param `Time` (in=True out=True) = `2.0`
