# Diag_DTC_De_Qualification_Time

Source: `EE1D0632-BE88-4D29-ADB2-C98D39149E9D.tbx`

- `MainLibrary.Serial` **Diag_DTC_De_Qualification_Time**
  - condition: `(_AD_.TestFailedBit == "1")and(_AD_.TimeOut <= self.DeQualificationTime+10.0)`
  - condition: `(_AD_.DTC_active == '7f') `
  - param `DTC` (in=True out=True) = `0x07010A`
  - param `DeQualificationTime` (in=True out=True) = `2.5`
  - param `Tolerance` (in=True out=True) = `2.5`
  - param `Operator` (in=True out=True) = `Equal`
  - `MainLibrary.Serial` **Serial**
    - condition: `(_AD_.TestFailedBit == "1")and(_AD_.TimeOut <= self.DeQualificationTime+10.0)`
    - condition: `(_AD_.DTC_active == '7f') `
    - param `Diag_Req` (in=True out=True) = `[u'0x19', u'0x06', u'0x08', u'0x61', u'0x15', u'0xff']`
    - param `DTC_active` (in=True out=True) = `00`
    - param `evaluation` (in=True out=True) = `Failed`
    - param `Spalten` (in=True out=True) = `[]`
    - param `Daten` (in=True out=True) = `[]`
    - param `Farben` (in=True out=True) = `[]`
    - param `Actual_DeQualification_Time` (in=True out=True) = `0.49699997901916504`
    - param `TestFailedBit` (in=True out=True) = `0`
    - param `ConfirmedBit` (in=True out=True) = `0`
    - param `TimeOut` (in=True out=True) = `0.4869999885559082`
    - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
      - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
      - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_CentrElectUDS`
      - param `PDU` (in=1 out=0) = `[u'0x10', u'0x01']`
      - param `ResultData` (in=0 out=1) = `{}`
    - `MainLibrary.Exec` **Exec**
      - python:
        ```python
        print self.DTC
        import time
        
        self.Diag_Req = [] 
        
        
        ##[u'0x19', u'0x06', u'0x08', u'0x84', u'0x15', u'0xff']
        
        
        self.Diag_Req.append(u'0x19')
        self.Diag_Req.append(u'0x06')
        self.Diag_Req.append('0x'+self.DTC[2:4])
        self.Diag_Req.append('0x'+self.DTC[4:6])
        self.Diag_Req.append('0x'+self.DTC[6:8])
        self.Diag_Req.append(u'0xff')
        
        print self.Diag_Req
        
        Time_Init = time.time()
        ```
    - `MainLibrary.Repeat` **Repeat**
      - condition: `(_AD_.TestFailedBit == "1")and(_AD_.TimeOut <= self.DeQualificationTime+10.0)`
      - condition: `(_AD_.TestFailedBit == "1")and(_AD_.TimeOut <= self.DeQualificationTime+10.0)`
      - `MainLibrary.Serial` **Diag_GenerService**
        - param `Diag_Request` (in=True out=True) = `[u'0x19', u'0x06', u'0x08', u'0x84', u'0x15', u'0xff']`
        - param `Expected_Response` (in=True out=True) = `POSITIVE RESPONSE`
        - param `Diag_Response` (in=False out=True) = `[u'59 06 08 61 15 00']`
        - param `EvalResult` (in=False out=True) = `Negative Response`
        - param `Result` (in=False out=True) = `Failed`
        - `RemoteDiagnosticsCOM.SyncHexService` **SyncHexService**
        - `MainLibrary.Exec` **GetResponseData**
          - python:
            ```python
            import asamd3
            CONST = asamd3.constants
            self.Diag_Response = []
            self.DTC_active = ' '
            self.EvalResult = "Negative Response"
            self.Result = "Failed"
            
            # Initialize _Responseparameters 
            _Responseparameters = {}
            
            # ***************************************************************************
            # GetResponseCode
            def GetResponseCode(Result):
                return Result.Responses.GetItemByIndex(0).State
            
            # ***************************************************************************
            # GetResponseparametersValues
            def GetResponseparametersValues(Result):
                global _Responseparameters
                _Responseparameters = {}
                # Get Responses from Result 
                Responses = Result.Responses
                for Index in range(Responses.Count):
                    Response = Responses.GetItemByIndex(Index)
                    # Get ResponseParameters     
                    ResponseParameters  =  Response.ResponseParameters
                    for Index in range(ResponseParameters.Count):
                        ResponseParameter = ResponseParameters.GetItemByIndex(Index)
                        GetResponseParameterValue(ResponseParameter)
                return _Responseparameters
            
                  
            # ***************************************************************************
            # GetResponseParameterValue
            def GetResponseParameterValue(ResponseParameter):
                # Get Parameters 
                Parameters = ResponseParameter.Parameters
                if Parameters.Count > 0:
                    for Counter in range(Parameters.Count):
                        GetResponseParameterValue(Parameters.GetItemByIndex(Counter))        
                else:
            		_Responseparameters[ResponseParameter.ShortName] = ResponseParameter.Value.ValueAsString 
                return _Responseparameters
            
            # **********************************************************************************
            
            # Get Results for the service Identification   
            #IdentificationResults = _AD_.Diag_Results.Results.Value
            l_Diag_Results = _AD_.Diag_Results.Results.Value
            
            if l_Diag_Results.ObjectType == CONST.eMCDRESULTS:
                myDiagResult = l_Diag_Results.GetItemByIndex(0)
            else:
                myDiagResult = l_Diag_Results
            
            # Get Identification values from the Results, Data Object.
            Responseparameters = GetResponseparametersValues(myDiagResult)
            
            # Get Responseparameters Object from AutomationDesk 
            OriginalParameterValue = {}
            OriginalParameterValue = Responseparameters
            
            print "Response: ", str(OriginalParameterValue)
            
            ResponseCode = GetResponseCode(myDiagResult)
            ##print "ResponseCode: ", ResponseCode
            
            self.Diag_Response =  OriginalParameterValue.values()
            Diag_Resp_String = self.Diag_Response[0]
            
            try:
                self.DTC_active = self.Diag_Response[0].split(' ')[5]
            except IndexError:
                self.DTC_active = self.Diag_Response[0].split(' ')[0]
                
            def add_hex(hex1, hex2):
                return hex(int(hex1, 16) + int(hex2, 16))
            
            Expected_Response = add_hex(self.Diag_Request[0], '0x40')
            Expected_Resp_ID = str(Expected_Response)
            
            Actual_Resp_ID = str(Diag_Resp_String[0:2])
            Neg_Resp_Code = str(Diag_Resp_String[6:])
            ##print Actual_Resp_ID
            ##print Neg_Resp_Code
            
            
            ##if self.Expected_Response == "POSITIVE RESPONSE":
            ##    if Actual_Resp_ID == Expected_Resp_ID[2:]:
            ##        print "Positve Response"
            ##        self.EvalResult = "Postive Response"
            ##        self.Result = "Passed"
            ##    else:
            ##        print "Negative Response"
            ##        self.EvalResult = "Negative Response"
            ##        self.Result = "Failed"
            
            ##elif self.Expected_Response == "NEGATIVE RESPONSE":
            ##    if Actual_Resp_ID == "7f":
            ##        print "Negative Response"
            ##        self.EvalResult = "Negative Response"
            ##        self.Result = "Passed"
            ##    else:
            ##        print "Positive Response"
            ##        self.EvalResult = "Postive Response"
            ##        self.Result = "Failed"
            
            ##elif self.Expected_Response == "0x10-generalReject":
            ##    if Actual_Resp_ID == "7f" and Neg_Resp_Code == "10":
            ##        print "Negative Response"
            ##        self.EvalResult = "Negative Response"
            ##        self.Result = "Passed"
            ##    else:
            ##        print "Positive Response"
            ##        self.EvalResult = "Postive Response"
            ##        self.Result = "Failed"
            
            ##elif self.Expected_Response == "0x11-serviceNotSupported":
            ##    if Actual_Resp_ID == "7f" and Neg_Resp_Code == "11":
            ##        print "Negative Response"
            ##        self.EvalResult = "Negative Response"
            ##        self.Result = "Passed"
            ##    else:
            ##        print "Positive Response"
            ##        self.EvalResult = "Postive Response"
            ##        self.Result = "Failed"
            
            ##elif self.Expected_Response == "0x12-subFunctionNotSupported":
            ##    if Actual_Resp_ID == "7f" and Neg_Resp_Code == "12":
            ##        print "Negative Response"
            ##        self.EvalResult = "Negative Response"
            ##        self.Result = "Passed"
            ##    else:
            ##        print "Positive Response"
            ##        self.EvalResult = "Postive Response"
            ##        self.Result = "Failed"
            
            ##elif self.Expected_Response == "0x13-incorrectMessageLengthOrInvalidFormat":
            ##    if Actual_Resp_ID == "7f" and Neg_Resp_Code == "13":
            ##        print "Negative Response"
            ##        self.EvalResult = "Negative Response"
            ##        self.Result = "Passed"
            ##    else:
            ##        print "Positive Response"
            ##        self.EvalResult = "Postive Response"
            ##        self.Result = "Failed"
            
            ##elif self.Expected_Response == "0x14-responseTooLong":
            ##    if Actual_Resp_ID == "7f" and Neg_Resp_Code == "14":
            ##        print "Negative Response"
            ##        self.EvalResult = "Negative Response"
            ##        self.Result = "Passed"
            ##    else:
            ##        print "Positive Response"
            ##        self.EvalResult = "Postive Response"
            ##        self.Result = "Failed"
            
            ##elif self.Expected_Response == "0x21-busyRepeatRequest":
            ##    if Actual_Resp_ID == "7f" and Neg_Resp_Code == "21":
            ##        print "Negative Response"
            ##        self.EvalResult = "Negative Response"
            ##        self.Result = "Passed"
            ##    else:
            ##        print "Positive Response"
            ##        self.EvalResult = "Postive Response"
            ##        self.Result = "Failed"
            
            ##elif self.Expected_Response == "0x22-conditionsNotCorrect":
            ##    if Actual_Resp_ID == "7f" and Neg_Resp_Code == "22":
            ##        print "Negative Response"
            ##        self.EvalResult = "Negative Response"
            ##        self.Result = "Passed"
            ##    else:
            ##        print "Positive Response"
            ##        self.EvalResult = "Postive Response"
            ##        self.Result = "Failed"
            
            ##elif self.Expected_Response == "0x24-requestSequenceError":
            ##    if Actual_Resp_ID == "7f" and Neg_Resp_Code == "24":
            ##        print "Negative Response"
            ##        self.EvalResult = "Negative Response"
            ##        self.Result = "Passed"
            ##    else:
            ##        print "Positive Response"
            ##        self.EvalResult = "Postive Response"
            ##        self.Result = "Failed"
            
            ##elif self.Expected_Response == "0x25-noResponseFromSubnetComponent":
            ##    if Actual_Resp_ID == "7f" and Neg_Resp_Code == "25":
            ##        print "Negative Response"
            ##        self.EvalResult = "Negative Response"
            ##        self.Result = "Passed"
            ##    else:
            ##        print "Positive Response"
            ##        self.EvalResult = "Postive Response"
            ##        self.Result = "Failed"
            
            ##elif self.Expected_Response == "0x26-failurePreventsExecutionOfRequestedAction":
            ##    if Actual_Resp_ID == "7f" and Neg_Resp_Code == "26":
            ##        print "Negative Response"
            ##        self.EvalResult = "Negative Response"
            ##        self.Result = "Passed"
            ##    else:
            ##        print "Positive Response"
            ##        self.EvalResult = "Postive Response"
            ##        self.Result = "Failed"
            
            ##elif self.Expected_Response == "0x31-requestOutOfRange":
            ##    if Actual_Resp_ID == "7f" and Neg_Resp_Code == "31":
            ##        print "Negative Response"
            ##        self.EvalResult = "Negative Response"
            ##        self.Result = "Passed"
            ##    else:
            ##        print "Positive Response"
            ##        self.EvalResult = "Postive Response"
            ##        self.Result = "Failed"
            
            ##elif self.Expected_Response == "0x33-securityAccessDenied":
            ##    if Actual_Resp_ID == "7f" and Neg_Resp_Code == "33":
            ##        print "Negative Response"
            ##        self.EvalResult = "Negative Response"
            ##        self.Result = "Passed"
            ##    else:
            ##        print "Positive Response"
            ##        self.EvalResult = "Postive Response"
            ##        self.Result = "Failed"
            
            ##elif self.Expected_Response == "0x35-invalidKey":
            ##    if Actual_Resp_ID == "7f" and Neg_Resp_Code == "35":
            ##        print "Negative Response"
            ##        self.EvalResult = "Negative Response"
            ##        self.Result = "Passed"
            ##    else:
            ##        print "Positive Response"
            ##        self.EvalResult = "Postive Response"
            ##        self.Result = "Failed"
            
            ##elif self.Expected_Response == "0x36-exceedNumberOfAttempts":
            ##    if Actual_Resp_ID == "7f" and Neg_Resp_Code == "36":
            ##        print "Negative Response"
            ##        self.EvalResult = "Negative Response"
            ##        self.Result = "Passed"
            ##    else:
            ##        print "Positive Response"
            ##        self.EvalResult = "Postive Response"
            ##        self.Result = "Failed"
            
            ##elif self.Expected_Response == "0x37-requiredTimeDelayNotExpired":
            ##    if Actual_Resp_ID == "7f" and Neg_Resp_Code == "37":
            ##        print "Negative Response"
            ##        self.EvalResult = "Negative Response"
            ##        self.Result = "Passed"
            ##    else:
            ##        print "Positive Response"
            ##        self.EvalResult = "Postive Response"
            ##        self.Result = "Failed"
            
            ##elif self.Expected_Response == "0x78-requestCorrectlyReceived-ResponsePending":
            ##    if Actual_Resp_ID == "7f" and Neg_Resp_Code == "78":
            ##        print "Negative Response"
            ##        self.EvalResult = "Negative Response"
            ##        self.Result = "Passed"
            ##    else:
            ##        print "Positive Response"
            ##        self.EvalResult = "Postive Response"
            ##        self.Result = "Failed"
            
            ##elif self.Expected_Response == "0x7e-subFunctionNotSupportedInActiveSession":
            ##    if Actual_Resp_ID == "7f" and Neg_Resp_Code == "7e":
            ##        print "Negative Response"
            ##        self.EvalResult = "Negative Response"
            ##        self.Result = "Passed"
            ##    else:
            ##        print "Positive Response"
            ##        self.EvalResult = "Postive Response"
            ##        self.Result = "Failed"
            
            ##elif self.Expected_Response == "0x7f-serviceNotSupportedInActiveSession":
            ##    if Actual_Resp_ID == "7f" and Neg_Resp_Code == "7f":
            ##        print "Negative Response"
            ##        self.EvalResult = "Negative Response"
            ##        self.Result = "Passed"
            ##    else:
            ##        print "Positive Response"
            ##        self.EvalResult = "Postive Response"
            ##        self.Result = "Failed"
            
            l_Diag_Results = None
            myDiagResult = None
            ```
      - `MainLibrary.Exec` **Exec1**
        - python:
          ```python
          import time
          ##Initializing bits to empty string
          self.TestFailedBit = '0'
          self.ConfirmedBit = '0'
          ##length = 0
          
          ##Function to Convert Decimal to Bits
          def decToBin(n):
              if n==0: return ''
              else:
                  return decToBin(n/2) + str(n%2)
          
          ##Converting to Bits
          if self.DTC_active == '7f':
              print 'Negative Response'
          else:
              DTCStatByte = decToBin(int(self.DTC_active,16))
          ##Finding the length of the byte
          
          ##Extracting bit values
          if self.DTC_active == '7f' or self.DTC_active == '00':
              pass
          else:
              length = len(DTCStatByte)
              self.TestFailedBit = DTCStatByte[length-1]
              self.ConfirmedBit = DTCStatByte[length-4]
          
          ##    print self.TestFailedBit
          ##    print self.ConfirmedBit
          self.TimeOut=0
          ## Time out if DTC not set
          self.TimeOut = time.time() - Time_Init
          ```
    - `MainLibrary.Exec` **Exec1**
      - python:
        ```python
        import time
        
        Time_Final = time.time()
        
        ##Calculating Qualification time
        self.Actual_DeQualification_Time = Time_Final - Time_Init
        print self.Actual_DeQualification_Time
        
        ##Calculating Tolerance
        DeQualificationTime_Min = self.DeQualificationTime - self.Tolerance
        DeQualificationTime_Max = self.DeQualificationTime + self.Tolerance
        
        ##Checking qualification time is same as expected value
        ## if Byte status of DTC has Bit 0 and 3 = 0 => DTC is not confirmed
        if self.Operator == "Equal":
            if int(self.Actual_DeQualification_Time * 10)/10.0 >= int(DeQualificationTime_Min * 10)/10.0 \
                and int(self.Actual_DeQualification_Time * 10)/10.0 <= int(DeQualificationTime_Max * 10)/10.0 \
                    and self.DTC_active != '7f' \
                        and not (self.TestFailedBit == '0' and self.ConfirmedBit == '0'):
                print 'Passed'
                self.evaluation = 'Passed'
            else:
                print 'Failed'
                self.evaluation = 'Failed'
        else:
            if int(self.Actual_DeQualification_Time * 10)/10.0 <= int(self.DeQualificationTime * 10)/10.0 \
                and self.DTC_active != '7f' \
                    and not (self.TestFailedBit == '0' and self.ConfirmedBit == '0'):
                print 'Passed'
                self.evaluation = 'Passed'
            else:
                print 'Failed'
                self.evaluation = 'Failed'
            
        ```
    - `MainLibrary.IfThenElse` **IfThenElse**
      - condition: `(_AD_.DTC_active == '7f') `
      - condition: `(_AD_.DTC_active == '7f') `
      - condition: `(_AD_.DTC_active == '7f') `
      - `Report.AddText` **AddText**
      - `Operation` **Operation**
    - `MainLibrary.Exec` **ReportText**
      - python:
        ```python
        
        #print _AD_.EvaluationResult
        #Spalten
        ##self.Spalten = ['Zeit [sec]','Expected Diag Response', 'Actual Diag Response']
        self.Spalten = ['Zeit [sec]','DTC Code','Expected DTC DeQualification Time','Expected DTC DeQualification Time_Min', 'Expected DTC DeQualification Time_Max','Actual DTC DeQualification Time']
        x = 1
        
        
        #if _AD_.EvaluationResult == 'Passed':
        if _AD_.evaluation == 'Passed':
            self.Farben  = [[black,black,black,black,black,black]]
        else:
            self.Farben  = [[black,black,black,black,black,red]]
        
        #Act_ResponseData = _AD_.EvalResult_Debug + str(str(Diag_Resp_String[0:2])
        ##Act_ResponseData = self.Diag_Response[0:2]
        ####print Act_ResponseData
        ##Act_ResponseData = Act_ResponseData[0]
        ####print Act_ResponseData
        ##if self.Expected_Response == "POSITIVE RESPONSE":
        ##    Act_ResponseData = Act_ResponseData[0:2]
        ####    print "Act_Resp_Data_Print",Act_ResponseData
        ##else:
        ##    Act_ResponseData = Act_ResponseData[6:]
        ####    print "Act_Resp_Data_Print",Act_ResponseData
        
        
        ##self.Daten = [['%.3f' % (time.time()-SequenceStartTime),'%s' % self.Expected_Response, 'Actual Response: 0x%s' % Act_ResponseData]]
        self.Daten = [['%.3f' % (time.time()-SequenceStartTime), '%f' % (int(self.DeQualificationTime*10)/10.0),'%.1f' % self.Tolerance,'%.1f' %self.Actual_DeQualification_Time]]
        if self.DTC_active == '7f' or (self.TestFailedBit == '0' and self.ConfirmedBit == '0'):
            self.Farben.append([black,black,black,black,black,red])
            self.Daten = [['%.3f' % (time.time()-SequenceStartTime),'%s'%self.DTC,'%.1f' % (int(self.DeQualificationTime*10)/10.0),'%.1f' % (int(DeQualificationTime_Min*10)/10.0),'%.1f' %(int(DeQualificationTime_Max*10)/10.0),'DTC not in error memory' ]]
        else:
            if _AD_.evaluation == 'Passed':
                self.Farben.append([black,black,black,black,black,green])
                self.Daten = [['%.3f' % (time.time()-SequenceStartTime),'%s'%self.DTC,'%.1f' %(int(self.DeQualificationTime*10)/10.0),'%.1f' %(int(DeQualificationTime_Min*10)/10.0),'%.1f' %(int(DeQualificationTime_Max*10)/10.0),'%.1f' %(int(self.Actual_DeQualification_Time*10)/10.0)]]
            else:
                self.Farben.append([black,black,black,black,black,red])
                if self.TestFailedBit == '1':
                    self.Daten = [['%.3f' % (time.time()-SequenceStartTime),'%s'%self.DTC,'%.1f' % (int(self.DeQualificationTime*10)/10.0),'%.1f' % (int(DeQualificationTime_Min*10)/10.0),'%.1f' %(int(DeQualificationTime_Max*10)/10.0),'DTC Not Passive' ]]
                else: 
                    self.Daten = [['%.3f' % (time.time()-SequenceStartTime),'%s'%self.DTC,'%.1f' % (int(self.DeQualificationTime*10)/10.0),'%.1f' % (int(DeQualificationTime_Min*10)/10.0),'%.1f' %(int(DeQualificationTime_Max*10)/10.0),'%.1f' %(int(self.Actual_DeQualification_Time*10)/10.0)]] 
        ```
    - `Report.AddTable` **AddTable**
    - `MainLibrary.Exec` **del Listen**
      - python:
        ```python
        self.Spalten = []
        self.Farben = []
        self.Daten = []
        ```
    - `MetaTemplate.Frame` **AddEvaluationResult1** -> `Test Builder.AddVerdict`
      - attr: State=PrototypeInstance
      - param `Attributes` (in=True out=False) = `{}`
      - param `Message` (in=True out=False) = `Diag_DTC_De_Qualification_Time`
