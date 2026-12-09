# Security_Access

Source: `F2E87BB6-F76C-4759-A320-63E920345F09.tbx`

- `MainLibrary.Serial` **Security_Access**
  - condition: `self.i < 6 and self.Response == 'Negative'`
  - condition: `self.Seed_write == 'TRUE'`
  - condition: `self.i < 6 and self.Response == 'Negative'`
  - condition: `self.Seed_write == 'TRUE'`
  - condition: `self.i < 6 and self.Response == 'Negative'`
  - condition: `self.Seed_write == 'TRUE'`
  - `MainLibrary.Serial` **Serial** **[DISABLED]**
    - condition: `self.i < 6 and self.Response == 'Negative'`
    - condition: `self.Seed_write == 'TRUE'`
    - condition: `self.i < 6 and self.Response == 'Negative'`
    - condition: `self.Seed_write == 'TRUE'`
    - param `PDU` (in=1 out=0) = `[u'0x2E', u'0xFF', u'0xFF', u'0xAA', u'0xAA', u'0xAA', u'0xAA', u'0xBB', u'0xBB', u'0xBB', u'0xBB', u'0xCC', u'0xCC', u'0xCC', u'0xCC', u'0xDD', u'0xDD', u'0xDD', u'0xDD']`
    - param `Verdict` (in=True out=True) = `Failed`
    - param `seed_x` (in=True out=True) = `9430799125805732006L`
    - param `Request_PDU_2` (in=True out=False) = `[39, 4, 161L, 183L, 16L, 166L]`
    - param `Seed_write` (in=True out=True) = `TRUE`
    - param `Msg_1` (in=True out=True) = `Seed calculation was successful`
    - param `Msg_2` (in=True out=True) = `Seeding key is unsuccessful `
    - `MainLibrary.Serial` **Extended_Session**
      - condition: `self.i < 6 and self.Response == 'Negative'`
      - param `i` (in=True out=True) = `0`
      - param `Response` (in=True out=True) = `Positive`
      - `MainLibrary.Repeat` **Repeat**
        - condition: `self.i < 6 and self.Response == 'Negative'`
        - condition: `self.i < 6 and self.Response == 'Negative'`
        - `MainLibrary.Serial` **Serial**
          - `Standard.LibraryLinkBlock` **DirectExecuteHexService1** -> `ControlDesk Access.DirectExecuteHexService`
            - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
            - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
            - param `PDU` (in=1 out=0) = `[u'0x10', u'0x03']`
          - `MainLibrary.Exec` **Exec**
            - python:
              ```python
              x = self.Res_Data
              y = x['Responses']
              y = y[0]
              self.Response = y['Response State']
              self.i = 0
              
              if self.Response == 'Positive':
                  print 'Diagnostics in Extended Session'
              else:
                  print 'Diagnostics is not in Extended Session, Try Again'
                  self.i = self.i+1
              ```
    - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
      - param `Time` (in=True out=True) = `2.0`
    - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
      - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
      - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
      - param `PDU` (in=1 out=0) = `[u'0x27', u'0x05']`
    - `Report.AddTable` **AddTable1**
    - `MainLibrary.Exec` **_response_check_request_1**
      - python:
        ```python
        #self.Seed_wrte = 'FALSE'
        #seed = []
        #self.Verdict = 'Failed'
        
        print "*****************************"
        print "*        SEEDING KEY         "
        print "*****************************"
        
        Mask = 0x2DCF57A9
        Not_Mask = 0
        cnt = 0x4A
        
        x = self.ResultData_1
        y = x['Responses']
        y = y[0]
        z = y['Response State']
        Response_Parameters = y['ResponseParameters']
        Respone_Details = Response_Parameters[0]
        seed = Respone_Details[1]
        
        print "Received seed"
        Received_Seed = seed[2:]
        
        for x in Received_Seed:
            print hex(x)
        
        if seed[0] == (0x27 + 0x40):
            self.Seed_write = 'TRUE'
            print "Successful in geting the parameters for seeding key"
            seed_1 = seed[2]
            seed_2 = seed[3]
            seed_3 = seed[4]
            seed_4 = seed[5]
            
            if cnt>0xDC:
                cnt = 0xFF
            else:
                cnt = cnt + 0x23
            
            calc = seed_1 * 256 * 256 * 256 + seed_2 * 256 * 256 + seed_3 * 256 + seed_4
            
            for x in range(cnt):
                if(calc & 0x80000000):
                    carry = 1
                    flag = 1
                else:
                    carry = 0
                    flag = 0
                    
                calc = calc << 1
                calc = calc & 0xFFFFFFFFFFFFFFFF
                
                if flag == 1:
                    calc = calc ^ Mask 
                else:
                    calc = calc ^ Not_Mask 
                    
            print hex(calc)
        
            self.seed_x = calc
        
            self.Verdict = 'Passed'
            self.Msg_1 = 'Seed calculation was successful'
            
        else:
            self.Seed_write = 'FALSE'
            print "Unsuccessful in geting the parameters for seeding key"
            self.Verdict = 'Failed'
            self.Msg_1 = 'Seed calcualtion was not successful because of negetive response from the ECU'
        
        ```
    - `Report.AddText` **AddText**
    - `MainLibrary.IfThenElse` **IfThenElse**
      - condition: `self.Seed_write == 'TRUE'`
      - condition: `self.Seed_write == 'TRUE'`
      - condition: `self.Seed_write == 'TRUE'`
      - `MainLibrary.Exec` **_pdu_request**
        - python:
          ```python
          print "preparing the PDU request to write the key"
          print hex(self.seed_x)
          a = (self.seed_x & 0xFF000000) >> 24
          b = (self.seed_x & 0x00FF0000) >> 16
          c = (self.seed_x & 0x0000FF00) >> 8
          d = (self.seed_x & 0x000000FF) 
          self.Request_PDU_2 = [0x27, 0x04,a,b,c,d]
          
          print "Calculated key"
          
          key = self.Request_PDU_2[2:]
          
          for x in key:
              print hex(x)
          ```
      - `Standard.LibraryLinkBlock` **DirectExecuteHexService1** -> `ControlDesk Access.DirectExecuteHexService`
        - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
        - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
        - param `PDU` (in=1 out=0) = `[u'0x2E', u'0xFF', u'0xFF', u'0xAA', u'0xAA', u'0xAA', u'0xAA', u'0xBB', u'0xBB', u'0xBB', u'0xBB', u'0xCC', u'0xCC', u'0xCC', u'0xCC', u'0xDD', u'0xDD', u'0xDD', u'0xDD']`
      - `MainLibrary.Exec` **_response_check_request_2**
        - python:
          ```python
          x = self.ResultData_2
          y = x['Responses']
          y= y[0]
          z = y['Response State']
          seed_1= y['ResponseParameters']
          seed_2 = seed_1[0]
          seed = seed_2[1]
          
          print seed
          
          if seed[0] == (0x27 + 0x40):
              self.Verdict = 'Passed'
              print "*****************************"
              print "*  SEEDING KEY SUCCESSFUL!   "
              print "*****************************"
              self.Msg_2 = 'Seeding key is successful '
          
          else:
              self.Verdict = 'Failed'
              print "*****************************"
              print "*  SEEDING KEY UNSUCCESSFUL!   "
              print "*****************************"
              self.Msg_2 = 'Seeding key is unsuccessful '
          
          ```
      - `Report.AddTable` **AddTable**
      - `MainLibrary.Exec` **_print_Fail**
        - python:
          ```python
          self.Verdict = 'Failed'
          print "*****************************"
          print "*  SEEDING KEY UNSUCCESSFUL!   "
          print "*****************************"
          self.Msg_2 = 'Seeding key is unsuccessful '
          
          ```
    - `Report.AddText` **AddText1**
    - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
      - attr: State=PrototypeInstance
      - param `Attributes` (in=True out=False) = `{}`
      - param `Message` (in=True out=False) = `  `
    - `MainLibrary.Serial` **Serial**
      - condition: `self.i < 6 and self.Response == 'Negative'`
      - condition: `self.Seed_write == 'TRUE'`
      - param `PDU` (in=1 out=0) = `[u'0x2E', u'0xFF', u'0xFF', u'0xAA', u'0xAA', u'0xAA', u'0xAA', u'0xBB', u'0xBB', u'0xBB', u'0xBB', u'0xCC', u'0xCC', u'0xCC', u'0xCC', u'0xDD', u'0xDD', u'0xDD', u'0xDD']`
      - param `Verdict` (in=True out=True) = `Passed`
      - param `seed_x` (in=True out=True) = `16140010412954543485L`
      - param `Request_PDU_2` (in=True out=False) = `[39, 6, 7L, 66L, 229L, 125L]`
      - param `Seed_write` (in=True out=True) = `TRUE`
      - param `Msg_1` (in=True out=True) = `Seed calculation was successful`
      - param `Msg_2` (in=True out=True) = `Seeding key is successful `
      - `MainLibrary.Serial` **Extended_Session**
        - condition: `self.i < 6 and self.Response == 'Negative'`
        - param `i` (in=True out=True) = `0`
        - param `Response` (in=True out=True) = `Positive`
        - `MainLibrary.Repeat` **Repeat**
          - condition: `self.i < 6 and self.Response == 'Negative'`
          - condition: `self.i < 6 and self.Response == 'Negative'`
          - `MainLibrary.Serial` **Serial**
            - `Standard.LibraryLinkBlock` **DirectExecuteHexService1** -> `ControlDesk Access.DirectExecuteHexService`
              - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
              - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
              - param `PDU` (in=1 out=0) = `[u'0x10', u'0x03']`
            - `MainLibrary.Exec` **Exec**
              - python:
                ```python
                x = self.Res_Data
                y = x['Responses']
                y = y[0]
                self.Response = y['Response State']
                self.i = 0
                
                if self.Response == 'Positive':
                    print 'Diagnostics in Extended Session'
                else:
                    print 'Diagnostics is not in Extended Session, Try Again'
                    self.i = self.i+1
                ```
      - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
        - param `Time` (in=True out=True) = `2.0`
      - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
        - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
        - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
        - param `PDU` (in=1 out=0) = `[u'0x27', u'0x05']`
      - `Report.AddTable` **AddTable1**
      - `MainLibrary.Exec` **_response_check_request_1**
        - python:
          ```python
          #self.Seed_wrte = 'FALSE'
          #seed = []
          #self.Verdict = 'Failed'
          
          print "*****************************"
          print "*        SEEDING KEY         "
          print "*****************************"
          
          Mask = 0x2DCF57A9
          Not_Mask = 0
          cnt = 0x4A
          
          x = self.ResultData_1
          y = x['Responses']
          y = y[0]
          z = y['Response State']
          Response_Parameters = y['ResponseParameters']
          Respone_Details = Response_Parameters[0]
          seed = Respone_Details[1]
          
          print "Received seed"
          Received_Seed = seed[2:]
          
          for x in Received_Seed:
              print hex(x)
          
          if seed[0] == (0x27 + 0x40):
              self.Seed_write = 'TRUE'
              print "Successful in geting the parameters for seeding key"
              seed_1 = seed[2]
              seed_2 = seed[3]
              seed_3 = seed[4]
              seed_4 = seed[5]
          
              if cnt>0xDC:
                  cnt = 0xFF
              else:
                  cnt = cnt + 0x23
              
              calc = seed_1 * 256 * 256 * 256 + seed_2 * 256 * 256 + seed_3 * 256 + seed_4
              
              for x in range(cnt):
                  if(calc & 0x80000000):
                      carry = 1
                      flag = 1
                  else:
                      carry = 0
                      flag = 0
                      
                  calc = calc << 1
                  calc = calc & 0xFFFFFFFFFFFFFFFF
                  
                  if flag == 1:
                      calc = calc ^ Mask 
                  else:
                      calc = calc ^ Not_Mask 
                      
              print hex(calc)
          
              self.seed_x = calc
          
              self.Verdict = 'Passed'
              self.Msg_1 = 'Seed calculation was successful'
              
          else:
              self.Seed_write = 'FALSE'
              print "Unsuccessful in geting the parameters for seeding key"
              self.Verdict = 'Failed'
              self.Msg_1 = 'Seed calcualtion was not successful because of negetive response from the ECU'
          
          ```
      - `Report.AddText` **AddText**
      - `MainLibrary.IfThenElse` **IfThenElse**
        - condition: `self.Seed_write == 'TRUE'`
        - condition: `self.Seed_write == 'TRUE'`
        - condition: `self.Seed_write == 'TRUE'`
        - `MainLibrary.Exec` **_pdu_request**
          - python:
            ```python
            print "preparing the PDU request to write the key"
            print hex(self.seed_x)
            a = (self.seed_x & 0xFF000000) >> 24
            b = (self.seed_x & 0x00FF0000) >> 16
            c = (self.seed_x & 0x0000FF00) >> 8
            d = (self.seed_x & 0x000000FF) 
            self.Request_PDU_2 = [0x27, 0x06,a,b,c,d]
            
            print "Calculated key"
            
            key = self.Request_PDU_2[2:]
            
            for x in key:
                print hex(x)
            ```
        - `Standard.LibraryLinkBlock` **DirectExecuteHexService1** -> `ControlDesk Access.DirectExecuteHexService`
          - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
          - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
          - param `PDU` (in=1 out=0) = `[u'0x2E', u'0xFF', u'0xFF', u'0xAA', u'0xAA', u'0xAA', u'0xAA', u'0xBB', u'0xBB', u'0xBB', u'0xBB', u'0xCC', u'0xCC', u'0xCC', u'0xCC', u'0xDD', u'0xDD', u'0xDD', u'0xDD']`
        - `MainLibrary.Exec` **_response_check_request_2**
          - python:
            ```python
            x = self.ResultData_2
            y = x['Responses']
            y= y[0]
            z = y['Response State']
            seed_1= y['ResponseParameters']
            seed_2 = seed_1[0]
            seed = seed_2[1]
            
            print seed
            
            if seed[0] == (0x27 + 0x40):
                self.Verdict = 'Passed'
                print "*****************************"
                print "*  SEEDING KEY SUCCESSFUL!   "
                print "*****************************"
                self.Msg_2 = 'Seeding key is successful '
            
            else:
                self.Verdict = 'Failed'
                print "*****************************"
                print "*  SEEDING KEY UNSUCCESSFUL!   "
                print "*****************************"
                self.Msg_2 = 'Seeding key is unsuccessful '
            
            ```
        - `Report.AddTable` **AddTable**
        - `MainLibrary.Exec` **_print_Fail**
          - python:
            ```python
            self.Verdict = 'Failed'
            print "*****************************"
            print "*  SEEDING KEY UNSUCCESSFUL!   "
            print "*****************************"
            self.Msg_2 = 'Seeding key is unsuccessful '
            
            ```
      - `Report.AddText` **AddText1**
      - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
        - attr: State=PrototypeInstance
        - param `Attributes` (in=True out=False) = `{}`
        - param `Message` (in=True out=False) = `  `
  - `MainLibrary.Serial` **Serial1**
    - condition: `self.i < 6 and self.Response == 'Negative'`
    - condition: `self.Seed_write == 'TRUE'`
    - param `PDU` (in=1 out=0) = `[u'0x2E', u'0xFF', u'0xFF', u'0xAA', u'0xAA', u'0xAA', u'0xAA', u'0xBB', u'0xBB', u'0xBB', u'0xBB', u'0xCC', u'0xCC', u'0xCC', u'0xCC', u'0xDD', u'0xDD', u'0xDD', u'0xDD']`
    - param `Verdict` (in=True out=True) = `Passed`
    - param `seed_x` (in=True out=True) = `16140010412954543485L`
    - param `Request_PDU_2` (in=True out=False) = `[39, 6, 7L, 66L, 229L, 125L]`
    - param `Seed_write` (in=True out=True) = `TRUE`
    - param `Msg_1` (in=True out=True) = `Seed calculation was successful`
    - param `Msg_2` (in=True out=True) = `Seeding key is successful `
    - `MainLibrary.Serial` **Extended_Session**
      - condition: `self.i < 6 and self.Response == 'Negative'`
      - param `i` (in=True out=True) = `0`
      - param `Response` (in=True out=True) = `Positive`
      - `MainLibrary.Repeat` **Repeat**
        - condition: `self.i < 6 and self.Response == 'Negative'`
        - condition: `self.i < 6 and self.Response == 'Negative'`
        - `MainLibrary.Serial` **Serial**
          - `Standard.LibraryLinkBlock` **DirectExecuteHexService1** -> `ControlDesk Access.DirectExecuteHexService`
            - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
            - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
            - param `PDU` (in=1 out=0) = `[u'0x10', u'0x03']`
          - `MainLibrary.Exec` **Exec**
            - python:
              ```python
              x = self.Res_Data
              y = x['Responses']
              y = y[0]
              self.Response = y['Response State']
              self.i = 0
              
              if self.Response == 'Positive':
                  print 'Diagnostics in Extended Session'
              else:
                  print 'Diagnostics is not in Extended Session, Try Again'
                  self.i = self.i+1
              ```
    - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
      - param `Time` (in=True out=True) = `2.0`
    - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
      - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
      - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
      - param `PDU` (in=1 out=0) = `[u'0x27', u'0x05']`
    - `Report.AddTable` **AddTable1**
    - `MainLibrary.Exec` **_response_check_request_1**
      - python:
        ```python
        #self.Seed_wrte = 'FALSE'
        #seed = []
        #self.Verdict = 'Failed'
        
        print "*****************************"
        print "*        SEEDING KEY         "
        print "*****************************"
        
        Mask = 0x2DCF57A9
        Not_Mask = 0
        cnt = 0x4A
        
        x = self.ResultData_1
        y = x['Responses']
        y = y[0]
        z = y['Response State']
        Response_Parameters = y['ResponseParameters']
        Respone_Details = Response_Parameters[0]
        seed = Respone_Details[1]
        
        print "Received seed"
        Received_Seed = seed[2:]
        
        for x in Received_Seed:
            print hex(x)
        
        if seed[0] == (0x27 + 0x40):
            self.Seed_write = 'TRUE'
            print "Successful in geting the parameters for seeding key"
            seed_1 = seed[2]
            seed_2 = seed[3]
            seed_3 = seed[4]
            seed_4 = seed[5]
        
            if cnt>0xDC:
                cnt = 0xFF
            else:
                cnt = cnt + 0x23
            
            calc = seed_1 * 256 * 256 * 256 + seed_2 * 256 * 256 + seed_3 * 256 + seed_4
            
            for x in range(cnt):
                if(calc & 0x80000000):
                    carry = 1
                    flag = 1
                else:
                    carry = 0
                    flag = 0
                    
                calc = calc << 1
                calc = calc & 0xFFFFFFFFFFFFFFFF
                
                if flag == 1:
                    calc = calc ^ Mask 
                else:
                    calc = calc ^ Not_Mask 
                    
            print hex(calc)
        
            self.seed_x = calc
        
            self.Verdict = 'Passed'
            self.Msg_1 = 'Seed calculation was successful'
            
        else:
            self.Seed_write = 'FALSE'
            print "Unsuccessful in geting the parameters for seeding key"
            self.Verdict = 'Failed'
            self.Msg_1 = 'Seed calcualtion was not successful because of negetive response from the ECU'
        
        ```
    - `Report.AddText` **AddText**
    - `MainLibrary.IfThenElse` **IfThenElse**
      - condition: `self.Seed_write == 'TRUE'`
      - condition: `self.Seed_write == 'TRUE'`
      - condition: `self.Seed_write == 'TRUE'`
      - `MainLibrary.Exec` **_pdu_request**
        - python:
          ```python
          print "preparing the PDU request to write the key"
          print hex(self.seed_x)
          a = (self.seed_x & 0xFF000000) >> 24
          b = (self.seed_x & 0x00FF0000) >> 16
          c = (self.seed_x & 0x0000FF00) >> 8
          d = (self.seed_x & 0x000000FF) 
          self.Request_PDU_2 = [0x27, 0x06,a,b,c,d]
          
          print "Calculated key"
          
          key = self.Request_PDU_2[2:]
          
          for x in key:
              print hex(x)
          ```
      - `Standard.LibraryLinkBlock` **DirectExecuteHexService1** -> `ControlDesk Access.DirectExecuteHexService`
        - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
        - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
        - param `PDU` (in=1 out=0) = `[u'0x2E', u'0xFF', u'0xFF', u'0xAA', u'0xAA', u'0xAA', u'0xAA', u'0xBB', u'0xBB', u'0xBB', u'0xBB', u'0xCC', u'0xCC', u'0xCC', u'0xCC', u'0xDD', u'0xDD', u'0xDD', u'0xDD']`
      - `MainLibrary.Exec` **_response_check_request_2**
        - python:
          ```python
          x = self.ResultData_2
          y = x['Responses']
          y= y[0]
          z = y['Response State']
          seed_1= y['ResponseParameters']
          seed_2 = seed_1[0]
          seed = seed_2[1]
          
          print seed
          
          if seed[0] == (0x27 + 0x40):
              self.Verdict = 'Passed'
              print "*****************************"
              print "*  SEEDING KEY SUCCESSFUL!   "
              print "*****************************"
              self.Msg_2 = 'Seeding key is successful '
          
          else:
              self.Verdict = 'Failed'
              print "*****************************"
              print "*  SEEDING KEY UNSUCCESSFUL!   "
              print "*****************************"
              self.Msg_2 = 'Seeding key is unsuccessful '
          
          ```
      - `Report.AddTable` **AddTable**
      - `MainLibrary.Exec` **_print_Fail**
        - python:
          ```python
          self.Verdict = 'Failed'
          print "*****************************"
          print "*  SEEDING KEY UNSUCCESSFUL!   "
          print "*****************************"
          self.Msg_2 = 'Seeding key is unsuccessful '
          
          ```
    - `Report.AddText` **AddText1**
    - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
      - attr: State=PrototypeInstance
      - param `Attributes` (in=True out=False) = `{}`
      - param `Message` (in=True out=False) = `  `
