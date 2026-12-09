# Identification_Values

Source: `27F112F4-62BE-4C02-9A78-281CCF315E86.tbx`

- `MainLibrary.Serial` **Identification_Values**
  - param `DID` (in=True out=False) = `[u'0x20', u'0x22']`
  - param `Identification_Data` (in=False out=True) = `[]`
  - `MainLibrary.Serial` **Identification_Values**
    - `MainLibrary.Serial` **Serial**
      - param `Request_PDU` (in=True out=True) = `[34, 32, 1]`
      - param `Print_Result` (in=True out=True) = `[[u'Odometer', 0, 0, u'Positive_Response', 'Positive_Response', 'Passed']]`
      - param `Color` (in=True out=True) = `[['black', 'black', 'black', 'black', 'black', 'black'], ['black', 'black', 'blue', 'black', 'blue', 'green']]`
      - param `Verdict` (in=True out=True) = `Passed`
      - param `Message` (in=True out=True) = `Measurement Value of Odometer is as expected`
      - `MainLibrary.Exec` **Exec**
        - python:
          ```python
          self.Request_PDU =  [u'0x22'] + self.DID
          
          print self.Request_PDU
          ```
      - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
        - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
        - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
        - param `PDU` (in=1 out=0) = `[34, 32, 1]`
      - `Report.CreateSubreport` **Diagnostic_Response**
        - `Report.AddTable` **AddTable**
      - `MainLibrary.Exec` **Exec1**
        - python:
          ```python
          #print self.ResultData
          
          x = self.ResultData
          y = x['Responses']
          y = y[0]
          Result_Data_Tuple = y['RESPONSE_PDU']
          
          Output_Data = []
          
          for x in Result_Data_Tuple:
              Output_Data.append(x)
              
          #print Output_Data
          
          self.Identification_Data = Output_Data[3:]
          
          print self.Identification_Data
          
          
          if Output_Data[0] == 98 and self.Expected_Response == "Positive_Response":
              print "Pass"
              self.Print_Result =  [[self.DID, self.Expected_Response , "Positive_Response" , self.Identification_Data , 'Passed']]
              self.Color = [['black','black','black','black','black'],['black','blue','blue','black','green']]
              self.Verdict = 'Passed'
              self.Message = "Reading Identification Value"
              
          elif Output_Data[0] == 98 and self.Expected_Response == "Negative_Response":
              print "Fail"
              self.Print_Result =  [[self.DID, self.Expected_Response , "Positive_Response" , self.Identification_Data , 'Failed']]
              self.Color = [['black','black','black','black','black'],['black','blue','blue','black','red']]
              self.Verdict = 'Failed'
              self.Message = "Reading Identification Value"
          
          elif Output_Data[0] == 127 and self.Expected_Response == "Negative_Response":
              print "Pass"
              self.Print_Result =  [[self.DID, self.Expected_Response , "Negative_Response" , self.Identification_Data , 'Passed']]
              self.Color = [['black','black','black','black','black'],['black','blue','blue','black','green']]
              self.Verdict = 'Passed'
              self.Message = "Reading Identification Value"
              
          elif Output_Data[0] == 127 and self.Expected_Response == "Positive_Response":
              print "Fail"
              self.Print_Result =  [[self.DID, self.Expected_Response , "Negative_Response" , self.Identification_Data , 'Failed']]
              self.Color = [['black','black','black','black','black'],['black','blue','blue','black','red']]
              self.Verdict = 'Failed'
              self.Message = "Reading Identification Value"
              
          else:
              print "Fail"
              self.Print_Result =  [[self.DID, self.Expected_Response , "Negative_Response" , self.Identification_Data , 'Failed']]
              self.Color = [['black','black','black','black','black'],['black','blue','blue','black','red']]
              self.Verdict = 'Failed'
              self.Message = "Reading Identification Value"
              
          #print self.Print_Result 
          print self.Message
          ```
      - `Report.AddTable` **AddTable**
      - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
        - attr: State=PrototypeInstance
        - param `Attributes` (in=True out=False) = `{}`
