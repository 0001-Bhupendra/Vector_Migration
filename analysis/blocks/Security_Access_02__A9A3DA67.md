# Security_Access_02

Source: `A9A3DA67-87E5-4F45-A691-BA5589BC13E5.tbx`

- `MainLibrary.Serial` **Security_Access_02**
  - condition: `self.Seed_write == 'TRUE'`
  - `MainLibrary.Serial` **Serial**
    - condition: `self.Seed_write == 'TRUE'`
    - param `PDU` (in=1 out=0) = `[u'0x2E', u'0xFF', u'0xFF', u'0xAA', u'0xAA', u'0xAA', u'0xAA', u'0xBB', u'0xBB', u'0xBB', u'0xBB', u'0xCC', u'0xCC', u'0xCC', u'0xCC', u'0xDD', u'0xDD', u'0xDD', u'0xDD']`
    - param `Verdict` (in=True out=True) = `Failed`
    - param `seed_x` (in=True out=True) = `9430799125805732006L`
    - param `Request_PDU_2` (in=True out=False) = `[39, 4, 161L, 183L, 16L, 166L]`
    - param `Seed_write` (in=True out=True) = `TRUE`
    - param `Msg_1` (in=True out=True) = `Seed calculation was successful`
    - param `Msg_2` (in=True out=True) = `Seeding key is unsuccessful `
    - `MainLibrary.Serial` **Extended_Session**
      - param `i` (in=True out=True) = `0`
      - param `Response` (in=True out=True) = `Positive`
      - `Standard.LibraryLinkBlock` **DirectExecuteHexService1** -> `ControlDesk Access.DirectExecuteHexService`
        - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
        - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
        - param `PDU` (in=1 out=0) = `[u'0x10', u'0x03']`
    - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
      - param `Time` (in=True out=True) = `2.0`
    - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
      - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
      - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
      - param `PDU` (in=1 out=0) = `[u'0x27', u'0x03']`
    - `Report.AddTable` **AddTable1**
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
          
          self.Request_PDU_2 = [0x27, 0x04,0x00,0x09,0x99,0x99]
          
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
