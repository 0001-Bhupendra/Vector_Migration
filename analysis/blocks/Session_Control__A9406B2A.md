# Session_Control

Source: `A9406B2A-A0AA-433A-8C11-73D53F072249.tbx`

- `MainLibrary.Serial` **Session_Control**
  - condition: `self.i < 6 and self.Response == 'Negative'`
  - `MainLibrary.Serial` **Serial**
    - condition: `self.i < 6 and self.Response == 'Negative'`
    - param `Req_PDU` (in=True out=True) = `[u'0x10', u'0x60']`
    - `MainLibrary.Exec` **Exec**
      - python:
        ```python
        if self.Session == 'Extended_Session':
            self.Req_PDU = [u'0x10', u'0x03']
        elif self.Session == 'End_Of_Line_Session':
            self.Req_PDU = [u'0x10', u'0x40']
        elif self.Session == 'After_Sales_Session':
            self.Req_PDU = [u'0x10', u'0x50']
        elif self.Session == 'Sys_Supplier_Specific_Session':
            self.Req_PDU = [u'0x10', u'0x60']
        elif self.Session == 'Programming_Session':
            self.Req_PDU = [u'0x10', u'0x02']
        else:
            self.Req_PDU = [u'0x10', u'0x01']
        
        print self.Req_PDU
        
        
        ```
    - `MainLibrary.Serial` **Extended_Session**
      - condition: `self.i < 6 and self.Response == 'Negative'`
      - param `i` (in=True out=True) = `7`
      - param `Response` (in=True out=True) = `Negative`
      - param `Print_Res` (in=True out=True) = `[[u'Sys_Supplier_Specific_Session', 'Fail']]`
      - param `Print_Color` (in=True out=True) = `[['black', 'black'], ['black', 'red']]`
      - param `Verdict` (in=True out=True) = `Failed`
      - param `Message` (in=True out=True) = `Diagnostics is not in Sys_Supplier_Specific_Session`
      - `MainLibrary.Exec` **Exec**
        - python:
          ```python
          self.i = 0
          ```
      - `MainLibrary.Repeat` **Repeat**
        - condition: `self.i < 6 and self.Response == 'Negative'`
        - condition: `self.i < 6 and self.Response == 'Negative'`
        - `MainLibrary.Serial` **Serial**
          - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
            - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
            - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
            - param `PDU` (in=1 out=0) = `[u'0x10', u'0x60']`
            - param `ResultData` (in=0 out=1) = `{}`
          - `Report.CreateSubreport` **Diagnostic_Response**
            - `Report.AddTable` **AddTable**
          - `MainLibrary.Exec` **Exec**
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
              
              self.NRC = hex(Response_PDU_List[2])
              
              #print y
              
              if Response_PDU_List[0] == 80:
                  print 'Diagnostics in ' + self.Session
                  self.Response = 'Positive'
              else:
                  print 'Diagnostics is not in ' + self.Session + ' , try again. Received NRC ' + self.NRC
                  self.i = self.i+1
                  self.Response = 'Negative'
                  print self.i
                  
              
              ```
        - `Standard.LibraryLinkBlock` **DirectExecuteHexService2** -> `ControlDesk Access.DirectExecuteHexService` **[DISABLED]**
          - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
          - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
          - param `PDU` (in=1 out=0) = `[u'0x3E', u'0x00']`
      - `MainLibrary.Exec` **Exec1**
        - python:
          ```python
          if self.Response == 'Positive' :
              #print "pass"
              self.Print_Res=  [[self.Session, 'Pass']]
              self.Print_Color = [['black','black'],['black','blue']]
              self.Verdict = 'Passed'
              self.Message = 'Diagnostics in ' + self.Session
          else:
              #print "fail"
              self.Print_Res=  [[self.Session, 'Fail']]
              self.Print_Color = [['black','black'],['black','red']]
              self.Verdict = 'Failed'
              self.Message = 'Diagnostics is not in ' + self.Session + '. Received NRC ' + self.NRC
          ```
      - `Report.AddTable` **AddTable**
      - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
        - attr: State=PrototypeInstance
        - param `Attributes` (in=True out=False) = `{}`
