# DTC_Passive

Source: `4CA0223A-35A6-4095-A041-B02F773D8BF1.tbx`

- `MainLibrary.Serial` **DTC_Passive**
  - condition: `self.Response_Code == 'No response'`
  - condition: `(_AD_.TestFailedBit == "0")and(_AD_.TimeOut <= self.QualificationTime+10.0)`
  - condition: `(_AD_.DTC_active == '7f') `
  - condition: `self.Response_Code == 'No response'`
  - `MainLibrary.Serial` **Serial1** **[DISABLED]**
    - condition: `self.Response_Code == 'No response'`
    - condition: `(_AD_.TestFailedBit == "0")and(_AD_.TimeOut <= self.QualificationTime+10.0)`
    - condition: `(_AD_.DTC_active == '7f') `
    - param `DTCs` (in=True out=False) = `{'0x909002': '0x2F'}`
    - param `Qualification_Time` (in=True out=True) = `4.7`
    - param `DTC` (in=True out=True) = `0x909002`
    - `MainLibrary.Serial` **DTC_Info**
      - `MainLibrary.ExecFile` **ExecFile**
        - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_DTC_Config.py`
      - `MainLibrary.Exec` **DTC_Info**
        - python:
          ```python
          Info = DTC_config[self.DTC_id]
          
          print Info
          
          #print self.DTCs
           
          Qua_Time = float(Info["Maturation_Time"])
          DeQua_Time = float(Info["DeMaturation_Time"])
          
          #Info assignment to read DTC in active state
          
          self.DTCs = Info['ID_Passive']
          
          #Info assignment to check the maturation time
          
          DTC_Dict = Info['ID_Passive']
          DTC = DTC_Dict.keys()
          
          #print DTC
          self.Qualification_Time = Qua_Time
          self.DTC = DTC[0]
          
          #print type(DTC[0])
          ```
    - `MainLibrary.Serial` **_impl**
      - condition: `self.Response_Code == 'No response'`
      - param `Request` (in=False out=True) = `['0x19', '0x2', '0x9']`
      - param `Response` (in=False out=True) = `['0x59', '0x2', '0xff', '0xc4', '0x27', '0x68', '0x6c', '0xc4', '0x33', '0x87', '0x6c', '0xd4', '0x14', '0x9', '0x28', '0xda', '0x22', '0x47', '0x6c', '0x90', '0xd', '0x12', '0x6c', '0x90', '0x1d', '0x12', '0x6c', '0x90', '0x24', '0x23', '0x6c', '0x90', '0x48', '0x13', '0x6c', '0x90', '0x48', '0x21'...`
      - param `Result` (in=False out=True) = `Failed`
      - param `Request_PDU` (in=True out=False) = `[u'0x19', u'0x02', u'0x09']`
      - param `Expected_DTCs` (in=False out=True) = `{'0x909002': '0x2F'}`
      - param `Actual_DTCs` (in=False out=True) = `{'0x930b23': '0x2f', '0x905814': '0x68', '0x906164': '0x2f', '0x902423': '0x6c', '0x909002': '0x2f', '0x906064': '0x2f'}`
      - param `Platform` (in=False out=True) = `ECUDiagnostics`
      - param `LogicalLink` (in=False out=True) = `LL_AllUDSSyste`
      - param `Response_Code` (in=False out=True) = `Positive Response`
      - param `NRC` (in=False out=True) = `0x13`
      - param `DTCs_WithOutBindOut` (in=False out=True) = `{'0x930b23': '0x2f', '0x905814': '0x68', '0x906164': '0x2f', '0x902423': '0x6c', '0x909002': '0x2f', '0x906064': '0x2f'}`
      - param `BlindoutDTCs` (in=False out=True) = `['0x905970', '0xc42768', '0x905564', '0x904821', '0xda2247', '0x907c96', '0x907111', '0xc43387', '0x901d12', '0xd41409', '0x904813', '0x905264', '0x900d12']`
      - `MainLibrary.Exec` **Diag_Gloabl_Variables_extraction**
        - python:
          ```python
          #retrieve  data from Gloabl varaibles file 
          self.Platform = Platform_Name
          self.LogicalLink = LogicalLink_Name
          self.BlindoutDTCs = BlindOut_DTCs
          ```
      - `MainLibrary.Exec` **Exec**
        - python:
          ```python
          self.Response_Code = 'No response'
          ```
      - `MainLibrary.While` **While**
        - condition: `self.Response_Code == 'No response'`
        - condition: `self.Response_Code == 'No response'`
        - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
          - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
          - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_CentrElectUDS`
          - param `PDU` (in=1 out=0) = `[u'0x10', u'0x09']`
        - `MainLibrary.Exec` **Response_Extraction_and_Result_Evaluation**
          - python:
            ```python
            self.Actual_DTCs = {}
            self.Expected_DTCs = {}
            self.DTCs_WithOutBindOut = {}
            
            temp_request_PDU = []
            print self.ResultData['REQUEST_PDU']
            tuple = self.ResultData['REQUEST_PDU']
            
            temp_request_PDU = []
            for x in tuple:
                temp_request_PDU.append(x)
            
            #temp_request_PDU = list(self.ResultData['REQUEST_PDU'])
            
            print temp_request_PDU
            
            temp_list=[]
            temp_list=self.ResultData['Responses']
            
            temp_dict={}
            temp_dict=temp_list[0]
            temp_response_PDU_Actual=[]
            print temp_dict
            print temp_dict['RESPONSE_PDU']
            
            for x in temp_dict['RESPONSE_PDU']:
                temp_response_PDU_Actual.append(x)
            #temp_response_PDU_Actual=list(temp_dict['RESPONSE_PDU'])
            
            #converting temp_response_PDU_Actual in decimal to hex and store to temp_response_PDU_Actual_hex
            temp_response_PDU_Actual_hex = []
            for item in temp_response_PDU_Actual:
                temp_response_PDU_Actual_hex.append(hex(item))
            
            self.Request=[]
            for item in temp_request_PDU:
                self.Request.append(hex(item))
            
            #temp_response_PDU_Actual in hex
            self.Response=[]
            for item in temp_response_PDU_Actual:
                self.Response.append(hex(item))
            
            print "Request PDU: ",self.Request
            print "Response PDU: ",self.Response
            
            #positive or negitive response calculation
            if (int(self.Request[0],16)+int('0x40',16)) == int(self.Response[0],16):
                self.Response_Code = 'Positive Response'
                #print self.Response_Code
                #delete first 3 elements from the list temp_response_PDU_Actual_hex
                del temp_response_PDU_Actual_hex[0]
                del temp_response_PDU_Actual_hex[0]
                del temp_response_PDU_Actual_hex[0]
                #creating DTCs dict from temp_response_PDU_Actual_hex
                count = 0
                DTCs_dict={}
                for i in range(1,(len(temp_response_PDU_Actual_hex)-1)):
                    if count <= (len(temp_response_PDU_Actual_hex)-1):
                        temp_DTC = ''
                        DTC_Byte0 = ''
                        DTC_Byte1 = ''
                        DTC_Byte2 = ''
                        DTC_Status_Byte = ''
                        DTC_Byte0 = temp_response_PDU_Actual_hex[count][2:]
                        if len(DTC_Byte0) == 1:
                            DTC_Byte0 = '0'+DTC_Byte0
                        else:
                            pass
                        DTC_Byte1 = temp_response_PDU_Actual_hex[count+1][2:]
                        if len(DTC_Byte1) == 1:
                            DTC_Byte1 = '0'+DTC_Byte1
                        else:
                            pass
                        DTC_Byte2 = temp_response_PDU_Actual_hex[count+2][2:]
                        if len(DTC_Byte2) == 1:
                            DTC_Byte2 = '0'+DTC_Byte2
                        else:
                            pass
                        temp_DTC ='0x'+DTC_Byte0+DTC_Byte1+DTC_Byte2
                    
                        DTC_Status_Byte = temp_response_PDU_Actual_hex[count+3][2:]
                        if len(DTC_Status_Byte) == 1:
                            DTC_Status_Byte = '0'+DTC_Status_Byte
                        else:
                            pass
                        temp_DTC_Status = '0x'+DTC_Status_Byte
                        DTCs_dict.update({temp_DTC:temp_DTC_Status})
                        count = 4*i
                    else:
                        pass
                self.DTCs_WithOutBindOut = DTCs_dict
                print "All DTCs: ", DTCs_dict
                #blindout DTCs status extraction from DTCs_dict
                if self.BlindoutDTCs == []:
                    pass
                else:
                    for item in DTCs_dict.keys():
                        if item in self.BlindoutDTCs:
                            del DTCs_dict[item]
                        else:
                            pass
                #adding bindout DTCs to the expected DTCs
                Actual_DTCs_temp = {}
                Expected_DTCs_temp = {}
                Actual_DTCs_temp =DTCs_dict
                Expected_DTCs_temp=self.DTCs
                print "BlindOutDTCs: ",self.BlindoutDTCs
                print "Actual_DTCs: ", Actual_DTCs_temp
                print "Expected_DTCs: ", Expected_DTCs_temp
                #converting expected and actual DTCs to decimal
                Actual_DTCs_temp_dec = {}
                Expected_DTCs_temp_dec = {}
                for item in Actual_DTCs_temp.keys():
                    Actual_DTCs_temp_dec.update({int(item,16):int(Actual_DTCs_temp[item],16)})
                for item in Expected_DTCs_temp.keys():
                    Expected_DTCs_temp_dec.update({int(item,16):int(Expected_DTCs_temp[item],16)})
                #Evaluation
                if cmp(Actual_DTCs_temp_dec,Expected_DTCs_temp_dec) == 0:
                    self.Result='Passed'
                else:
                    self.Result='Failed'
                print self.Result
                self.Actual_DTCs = Actual_DTCs_temp
                self.Expected_DTCs = Expected_DTCs_temp
            elif int(self.Response[0],16) == int('0x7f',16):
                self.Response_Code = 'Negitive Response'
                self.Result='Failed'
                self.NRC = self.Response[2]
            else:
                self.Response_Code = 'No response'
                self.Result='Failed'
            
            ```
        - `Report.AddDataObjects` **AddDataObjects**
          - param `Request` (in=True out=True) = `[]`
          - param `Response` (in=True out=True) = `[]`
          - param `DTCs` (in=True out=True) = `{}`
          - param `BlindOutDTCs` (in=True out=True) = `[]`
          - param `ExpectedDTCs` (in=True out=True) = `{}`
          - param `ActualDTCs` (in=True out=True) = `{}`
        - `MainLibrary.Serial` **Report_Generation**
          - param `Column` (in=True out=True) = `['Time', 'BlindOutDTCs', 'ExpectedDTCs', 'ActualDTCs', 'Result']`
          - param `Color` (in=True out=True) = `[[(0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0)], [(0, 0, 0), (0, 0, 0), (0, 0, 0), (255, 0, 0), (255, 0, 0)]]`
          - param `Data` (in=True out=True) = `[['216.023', "['0x905970', '0xc42768', '0x905564', '0x904821', '0xda2247', '0x907c96', '0x907111', '0xc43387', '0x901d12', '0xd41409', '0x904813', '0x905264', '0x900d12']", "{'0x909002': '0x2F'}", "{'0x905814': '0x68', '0x930b23': '0x2f', '0x906164': '0x2f', '0x906064': '0x2f', '0x902423': '0x6c', '...`
          - `MainLibrary.Exec` **ReportText**
            - python:
              ```python
              self.Column=[]
              self.Color=[]
              self.Data=[]
              if self.Response_Code == 'Positive Response' and self.Result=='Passed':
                  self.Column = ['Time','BlindOutDTCs','ExpectedDTCs','ActualDTCs','Result']
                  self.Color=[[black, black, black,black,black]]
                  self.Data=[['%.3f' % (time.time()-SequenceStartTime),'%s' % self.BlindoutDTCs,'%s' % self.Expected_DTCs,'%s' % self.Actual_DTCs,'%s' % self.Result]]
                  self.Color.append([black, black, black,green,green])
              elif self.Response_Code == 'Positive Response' and self.Result=='Failed':
                  self.Column = ['Time','BlindOutDTCs','ExpectedDTCs','ActualDTCs','Result']
                  self.Color=[[black, black, black,black, black]]
                  self.Data=[['%.3f' % (time.time()-SequenceStartTime),'%s' % self.BlindoutDTCs,'%s' % self.Expected_DTCs,'%s' % self.Actual_DTCs,'%s' % self.Result]]
                  self.Color.append([black, black, black,red, red])
              elif self.Response_Code == 'Negitive Response' and self.Result=='Failed':
                  self.Column = ['Time','Expected_Response' 'NRC','Actual_Response','Result']
                  self.Color=[[black, black, black, black, black]]
                  self.Data=[['%.3f' % (time.time()-SequenceStartTime),'%s' % 'Positive Response','%s' % self.NRC,'%s' % self.Response_Code,'%s' % self.Result]]
                  self.Color.append([black, black, red, red, red])
              else:
                  self.Column = ['Time','Expected_Response' ,'Actual_Response','Result']
                  self.Color=[[black, black, black, black]]
                  self.Data=[['%.3f' % (time.time()-SequenceStartTime),'%s' % 'Positive Response','%s' % self.Response_Code,'%s' % self.Result]]
                  self.Color.append([black, black, red, red])
              ```
          - `Report.AddTable` **AddTable**
      - `MetaTemplate.Frame` **AddVerdict** -> `Test Builder.AddVerdict`
        - attr: State=PrototypeInstance
        - param `Attributes` (in=True out=False) = `{}`
    - `MainLibrary.Serial` **Diag_DTC_Qual_and_DeQual_Time_Measurement1** **[DISABLED]**
      - condition: `(_AD_.TestFailedBit == "0")and(_AD_.TimeOut <= self.QualificationTime+10.0)`
      - condition: `(_AD_.DTC_active == '7f') `
      - param `DTC` (in=True out=True) = `0x07010A`
      - param `Qual_Or_DeQual_Time` (in=True out=True) = `QualificationTime`
      - param `Time_Value` (in=True out=True) = `2.5`
      - param `Operator` (in=True out=True) = `Equal`
      - param `Tolerance` (in=True out=True) = `0.1`
      - `MainLibrary.Serial` **_impl**
        - condition: `(_AD_.TestFailedBit == "0")and(_AD_.TimeOut <= self.QualificationTime+10.0)`
        - condition: `(_AD_.DTC_active == '7f') `
        - param `Diag_Req` (in=True out=True) = `[u'0x19', u'0x06', u'0x90', u'0x90', u'0x02', u'0xff']`
        - param `DTC_active` (in=True out=True) = ` `
        - param `evaluation` (in=True out=True) = `Failed`
        - param `Actual_Qualification_Time` (in=True out=True) = `3.1530001163482666`
        - param `TestFailedBit` (in=True out=True) = `1`
        - param `ConfirmedBit` (in=True out=True) = `1`
        - param `TimeOut` (in=True out=True) = `3.1500000953674316`
        - param `Time_Init` (in=True out=True) = `1612158647.385`
        - param `Float1` (in=True out=True) = `0.0`
        - param `QualificationTime` (in=True out=True) = `0.0`
        - `MainLibrary.Exec` **Exec**
          - python:
            ```python
            print self.DTC
            import time
            self.Diag_Req = [] 
            
            self.Diag_Req.append(u'0x19')
            self.Diag_Req.append(u'0x06')
            self.Diag_Req.append(unicode('0x'+self.DTC[2:4], "utf-8"))
            self.Diag_Req.append(unicode('0x'+self.DTC[4:6], "utf-8"))
            self.Diag_Req.append(unicode('0x'+self.DTC[6:8], "utf-8"))
            self.Diag_Req.append(u'0xff')
            
            self.Time_Init = 0
            self.Time_Init = time.time()
            
            #print self.Diag_Req
            
            
            
                
            ```
        - `MainLibrary.Repeat` **Repeat**
          - condition: `(_AD_.TestFailedBit == "0")and(_AD_.TimeOut <= self.QualificationTime+10.0)`
          - condition: `(_AD_.TestFailedBit == "0")and(_AD_.TimeOut <= self.QualificationTime+10.0)`
          - `MainLibrary.Serial` **Diag_GenerService**
            - param `Diag_Request` (in=True out=True) = `[u'0x19', u'0x06', u'0x08', u'0x84', u'0x15', u'0xff']`
            - param `Diag_Response` (in=False out=True) = `[]`
            - `RemoteDiagnosticsCOM.SyncHexService` **SyncHexService**
            - `MainLibrary.Exec` **GetResponseData**
              - python:
                ```python
                import asamd3
                CONST = asamd3.constants
                self.Diag_Response = []
                self.DTC_active = ' '
                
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
                print "ResponseCode: ", ResponseCode
                
                self.Diag_Response =  OriginalParameterValue.values()
                Diag_Resp_String = self.Diag_Response[0]
                
                try:
                    self.DTC_active = self.Diag_Response[0].split(' ')[5]
                except IndexError:
                    self.DTC_active = self.Diag_Response[0].split(' ')[0]
                
                l_Diag_Results = None
                myDiagResult = None
                ```
          - `MainLibrary.Exec` **Exec1**
            - python:
              ```python
              import time
              self.TestFailedBit = '0'
              self.ConfirmedBit = '0'
              
              def decToBin(n):
                  if n==0:
                      return ''
                  else:
                      return decToBin(n/2) + str(n%2)
              
              if self.DTC_active == '7f':
                  print 'Negative Response'
              else:
                  DTCStatByte = decToBin(int(self.DTC_active,16))
              
              if self.DTC_active == '00' or self.DTC_active == '7f':
                  pass
              else:
                  length = 0
                  length = len(DTCStatByte)
                  self.TestFailedBit = DTCStatByte[length-1]
                  self.ConfirmedBit = DTCStatByte[length-4]
              
              self.TimeOut=0
              self.TimeOut = time.time() - self.Time_Init
              ```
        - `MainLibrary.IfThenElse` **IfThenElse**
          - condition: `(_AD_.DTC_active == '7f') `
          - condition: `(_AD_.DTC_active == '7f') `
          - condition: `(_AD_.DTC_active == '7f') `
          - `Report.AddText` **AddText**
          - `Operation` **Operation**
        - `MainLibrary.Exec` **Exec1**
          - python:
            ```python
            import time
            
            Time_Final = time.time()
            
            print Time_Final - self.Time_Init
            
            self.Actual_Qualification_Time = Time_Final - self.Time_Init
            print self.Actual_Qualification_Time
            
            ##Calculating Tolerance
            QualificationTime_Min = self.QualificationTime - self.Tolerance
            QualificationTime_Max = self.QualificationTime + self.Tolerance
            
            ##Checking qualification time is same as expected value
            if self.Operator == "Equal":
                if int(self.Actual_Qualification_Time * 10)/10.0 >= int(QualificationTime_Min * 10)/10.0 and int(self.Actual_Qualification_Time * 10)/10.0 <= int(QualificationTime_Max * 10)/10.0 and self.DTC_active != '7f':
                    print 'Passed'
                    self.evaluation = 'Passed'
                else:
                    print 'Failed'
                    self.evaluation = 'Failed'
            else:
                if int(self.Actual_Qualification_Time * 10)/10.0 <= int(self.QualificationTime * 10)/10.0 and self.DTC_active != '7f':
                    print 'Passed'
                    self.evaluation = 'Passed'
                else:
                    print 'Failed'
                    self.evaluation = 'Failed'
            ```
        - `MainLibrary.Serial` **Report_Generation**
          - param `Spalten` (in=True out=True) = `['Zeit [sec]', 'DTC Code', 'Expected DTC Qualification Time', 'Expected DTC Qualification Time_Min', 'Expected DTC Qualification Time_Max', 'Actual DTC Qualification Time']`
          - param `Daten` (in=True out=True) = `[['1391.733', u'0x060809', '5.0', '4.0', '6.0', '3.1']]`
          - param `Farben` (in=True out=True) = `[[(0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (255, 0, 0)], [(0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (255, 0, 0)]]`
          - `MainLibrary.Exec` **ReportText**
            - python:
              ```python
              self.Spalten = []
              self.Farben = []
              self.Daten = []
              
              #print _AD_.EvaluationResult
              #Spalten
              ##self.Spalten = ['Zeit [sec]','Expected Diag Response', 'Actual Diag Response']
              self.Spalten = ['Zeit [sec]', 'DTC Code','Expected DTC Qualification Time','Expected DTC Qualification Time_Min', 'Expected DTC Qualification Time_Max','Actual DTC Qualification Time']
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
              self.Daten = [['%.3f' % (time.time()-SequenceStartTime), '%.1f' % self.QualificationTime,'%.1f' % self.Tolerance,'%.1f' %self.Actual_Qualification_Time]]
              if _AD_.evaluation == 'Passed':
                  self.Farben.append([black,black,black,black,black,green])
                  self.Daten = [['%.3f' % (time.time()-SequenceStartTime),'%s'%self.DTC,'%.1f' % (int(self.QualificationTime*10)/10.0),'%.1f' % (int(QualificationTime_Min*10)/10.0),'%.1f' % (int(QualificationTime_Max*10)/10.0),'%.1f' %(int(self.Actual_Qualification_Time*10)/10.0)]]
              else:
              	self.Farben.append([black,black,black,black,black,red])
              	if self.TestFailedBit == '0':
              		self.Daten = [['%.3f' % (time.time()-SequenceStartTime),'%s'%self.DTC,'%.1f' % (int(self.QualificationTime*10)/10.0),'%.1f' % (int(QualificationTime_Min*10)/10.0),'%.1f' % (int(QualificationTime_Max*10)/10.0),'DTC Not Active']]
              	else:
              		self.Daten = [['%.3f' % (time.time()-SequenceStartTime),'%s'%self.DTC,'%.1f' % (int(self.QualificationTime*10)/10.0),'%.1f' % (int(QualificationTime_Min*10)/10.0),'%.1f' % (int(QualificationTime_Max*10)/10.0),'%.1f' %(int(self.Actual_Qualification_Time*10)/10.0)]]
              ```
          - `Report.AddTable` **AddTable**
          - `MetaTemplate.Frame` **AddEvaluationResult1** -> `Test Builder.AddVerdict`
            - attr: State=PrototypeInstance
            - param `Attributes` (in=True out=False) = `{}`
            - param `Message` (in=True out=False) = `AddEvaluationResult "AddEvaluationResult1"`
  - `MainLibrary.Serial` **Check_DTC_Status**
    - condition: `self.Response_Code == 'No response'`
    - param `Status` (in=True out=True) = `Passive`
    - `MainLibrary.Serial` **Check_DTC_Status**
      - condition: `self.Response_Code == 'No response'`
      - param `DTCs` (in=True out=False) = `{'0x909002': '0x2F'}`
      - param `DTC` (in=True out=True) = `0x909002`
      - `MainLibrary.Serial` **SW_Version**
        - `MainLibrary.Serial` **Serial**
          - param `SW_Version` (in=True out=True) = `FER_C0.7.0`
          - param `List` (in=True out=True) = `[]`
          - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
            - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
            - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
            - param `PDU` (in=1 out=0) = `[u'0x22', u'0xF1', u'0x81']`
          - `MainLibrary.Exec` **Exec**
            - python:
              ```python
              x = self.ResultData
              y = x['Responses']
              y = y[0]
              Result_Data = y['RESPONSE_PDU'] 
              
              Result_Data_Hex = []
              
              #print Result_Data
              
              for x in Result_Data:
                  Result_Data_Hex.append(hex(x))
                  
              #print Result_Data_Hex
              
              Data = Result_Data_Hex[5:15]
              
              #print Data
              
              String_Data = ""
              
              for x in Data:
                  String_Data = String_Data + (x[2:])
                  
              #print String_Data
              
              self.SW_Version = String_Data.decode("hex")
              
              self.List = [self.SW_Version]
              
              #print self.SW_Version
              ```
          - `Standard.LibraryLinkBlock` **DirectExecuteHexService1** -> `ControlDesk Access.DirectExecuteHexService`
            - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
            - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
            - param `PDU` (in=1 out=0) = `[u'0x22', u'0xF1', u'0x95']`
          - `MainLibrary.Exec` **Exec1**
            - python:
              ```python
              import time
              from datetime import date
              from datetime import datetime
              
              x = self.ResultData
              y = x['Responses']
              y = y[0]
              Result_Data = y['RESPONSE_PDU'] 
              
              Result_Data_Hex = []
              
              #print Result_Data
              
              for x in Result_Data:
                  Result_Data_Hex.append(hex(x))
                  
              #print Result_Data_Hex
              
              Data = Result_Data_Hex[3:5]
              
              #print Data
              
              String_Data = ""
              
              for x in Data:
                  String_Data = String_Data + (x[2:])
                  
              #print String_Data
              
              self.List[0] = self.List[0]+" V0"+String_Data
              
              #print self.List
              date_today = str(date.today().strftime("%Y%m%d"))
              time_now = str(datetime.now().strftime("%H%M%S"))
              date_time = "Time_Stamp : "+date_today+"_"+time_now+"; "
              
              String_sw_version = "SW_Ver : "+str(self.List[0])+"; "
              
              sequence_name = "TC_Name : "+_AD_._INFO_.SequenceName+"; "
              
              DTC_master = open("P:\Ferrari\Model_Exp_Files_Ferrari\CDNG_Experiment\Project_BCM_Ferrari\Master_DTC_File\Master_DTC.txt",'a')
              DTC_master.write(date_time)
              DTC_master.write(String_sw_version)
              DTC_master.write(sequence_name)
              DTC_master.write("DTC_ID : ")
              DTC_master.close()
              
              ```
          - `Report.AddTable` **AddTable** **[DISABLED]**
      - `MainLibrary.Serial` **DTC_Info**
        - `MainLibrary.ExecFile` **ExecFile**
          - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_DTC_Config.py`
        - `MainLibrary.Exec` **DTC_Info**
          - python:
            ```python
            Info = DTC_config[self.DTC_ID]
            
            #print Info
            
            #print self.DTCs
             
            
            self.DTCs = Info['ID_Active']
            
            #Info assignment to check the maturation time
            
            DTC_Dict = Info['ID_Active']
            DTC = DTC_Dict.keys()
            
            #print DTC
            #self.Qualification_Time = Qua_Time
            self.DTC = DTC[0]
            self.DTC = self.DTC.lower()
            print "DTC to Check : " +  self.DTC
            
            #print type(DTC[0])
            ```
      - `MainLibrary.Serial` **Serial**
        - condition: `self.Response_Code == 'No response'`
        - param `Response` (in=False out=True) = `['0x59', '0x2', '0xff', '0xc4', '0x27', '0x68', '0x6c', '0xc4', '0x33', '0x87', '0x6c', '0xd4', '0x14', '0x9', '0x28', '0xda', '0x22', '0x47', '0x6c', '0x90', '0xd', '0x12', '0x6c', '0x90', '0x1d', '0x12', '0x6c', '0x90', '0x24', '0x23', '0x6c', '0x90', '0x48', '0x13', '0x6c', '0x90', '0x48', '0x21'...`
        - param `Platform` (in=False out=True) = `ECUDiagnostics`
        - param `LogicalLink` (in=False out=True) = `LL_AllUDSSyste`
        - param `Response_Code` (in=False out=True) = `Positive Response`
        - param `Color` (in=True out=True) = `[[(0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0)], [(0, 0, 0), (0, 0, 0), (0, 0, 0), (255, 0, 0), (255, 0, 0)]]`
        - param `Data` (in=True out=True) = `[['216.023', "['0x905970', '0xc42768', '0x905564', '0x904821', '0xda2247', '0x907c96', '0x907111', '0xc43387', '0x901d12', '0xd41409', '0x904813', '0x905264', '0x900d12']", "{'0x909002': '0x2F'}", "{'0x905814': '0x68', '0x930b23': '0x2f', '0x906164': '0x2f', '0x906064': '0x2f', '0x902423': '0x6c', '...`
        - param `Request` (in=True out=True) = `[]`
        - `MainLibrary.Exec` **Exec**
          - python:
            ```python
            self.Platform = Platform_Name
            self.LogicalLink = LogicalLink_Name
            self.Response_Code = 'No response'
            ```
        - `MainLibrary.While` **While**
          - condition: `self.Response_Code == 'No response'`
          - condition: `self.Response_Code == 'No response'`
          - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
            - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
            - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_CentrElectUDS`
            - param `PDU` (in=1 out=0) = `[u'0x19', u'0x02', u'0x2F']`
          - `MainLibrary.Exec` **Response_Extraction_and_Result_Evaluation**
            - python:
              ```python
              temp_request_PDU = []
              self.Color=[]
              self.Data=[]
              #print self.ResultData['REQUEST_PDU']
              tuple = self.ResultData['REQUEST_PDU']
              
              temp_request_PDU = []
              for x in tuple:
                  temp_request_PDU.append(x)
              
              #temp_request_PDU = list(self.ResultData['REQUEST_PDU'])
              
              #print temp_request_PDU
              
              temp_list=[]
              temp_list=self.ResultData['Responses']
              
              temp_dict={}
              temp_dict=temp_list[0]
              temp_response_PDU_Actual=[]
              #print temp_dict
              #print temp_dict['RESPONSE_PDU']
              
              for x in temp_dict['RESPONSE_PDU']:
                  temp_response_PDU_Actual.append(x)
              #temp_response_PDU_Actual=list(temp_dict['RESPONSE_PDU'])
              
              #converting temp_response_PDU_Actual in decimal to hex and store to temp_response_PDU_Actual_hex
              temp_response_PDU_Actual_hex = []
              for item in temp_response_PDU_Actual:
                  temp_response_PDU_Actual_hex.append(hex(item))
              
              self.Request=[]
              for item in temp_request_PDU:
                  self.Request.append(hex(item))
              
              #temp_response_PDU_Actual in hex
              self.Response=[]
              for item in temp_response_PDU_Actual:
                  self.Response.append(hex(item))
              
              
              print "Request PDU: ",self.Request
              print "Response PDU: ",self.Response
              
              #positive or negitive response calculation
              if (int(self.Request[0],16)+int('0x40',16)) == int(self.Response[0],16):
                  self.Response_Code = 'Positive Response'
                  #print self.Response_Code
                  #delete first 3 elements from the list temp_response_PDU_Actual_hex
                  del temp_response_PDU_Actual_hex[0]
                  del temp_response_PDU_Actual_hex[0]
                  del temp_response_PDU_Actual_hex[0]
                  #creating DTCs dict from temp_response_PDU_Actual_hex
                  count = 0
                  DTCs_dict={}
                  for i in range(1,(len(temp_response_PDU_Actual_hex)-1)):
                      if count <= (len(temp_response_PDU_Actual_hex)-1):
                          temp_DTC = ''
                          DTC_Byte0 = ''
                          DTC_Byte1 = ''
                          DTC_Byte2 = ''
                          DTC_Status_Byte = ''
                          DTC_Byte0 = temp_response_PDU_Actual_hex[count][2:]
                          if len(DTC_Byte0) == 1:
                              DTC_Byte0 = '0'+DTC_Byte0
                          else:
                              pass
                          DTC_Byte1 = temp_response_PDU_Actual_hex[count+1][2:]
                          if len(DTC_Byte1) == 1:
                              DTC_Byte1 = '0'+DTC_Byte1
                          else:
                              pass
                          DTC_Byte2 = temp_response_PDU_Actual_hex[count+2][2:]
                          if len(DTC_Byte2) == 1:
                              DTC_Byte2 = '0'+DTC_Byte2
                          else:
                              pass
                          temp_DTC ='0x'+DTC_Byte0+DTC_Byte1+DTC_Byte2
                          DTC_Status_Byte = temp_response_PDU_Actual_hex[count+3][2:]
                          if len(DTC_Status_Byte) == 1:
                              DTC_Status_Byte = '0'+DTC_Status_Byte
                          else:
                              pass
                          temp_DTC_Status = '0x'+DTC_Status_Byte
                          DTCs_dict.update({temp_DTC:temp_DTC_Status})
                          count = 4*i
                      else:
                          pass
                  print "All DTCs: ", DTCs_dict
                  DTC_master = open("P:\Ferrari\Model_Exp_Files_Ferrari\CDNG_Experiment\Project_BCM_Ferrari\Master_DTC_File\Master_DTC.txt",'a')
                  for key, value in DTCs_dict.items():
                      DTC_master.write('%s:%s, ' % (key, value))
                  DTC_master.write('\n')
                  DTC_master.close()
                  
                  if(DTCs_dict.has_key(self.DTC) and DTCs_dict[self.DTC]=='0x2f'):
                      str1= "Active"
                  elif(DTCs_dict.has_key(self.DTC) and DTCs_dict[self.DTC]=='0x2e'):
                      str1= "Passive"
                  elif(DTCs_dict.has_key(self.DTC)==0):
                      str1= "Not_Active"
                  else:
                      str1 = DTCs_dict[self.DTC]
                  
                  if(DTCs_dict.has_key(self.DTC) and DTCs_dict[self.DTC]=='0x2f' and self.Status=="Active"):
                      self.Result = "Passed"
                      self.Color=[[black,black,black,black],[black,black,black,green]]
                      self.Data=[[self.DTC,self.Status,str1,"Passed"]]
                  elif(DTCs_dict.has_key(self.DTC) and DTCs_dict[self.DTC]=='0x2e' and self.Status=="Passive"):
                      self.Result = "Passed"
                      self.Color=[[black,black,black,black],[black,black,black,green]]
                      self.Data=[[self.DTC,self.Status,str1,"Passed"]]
                  elif(DTCs_dict.has_key(self.DTC)==0 and self.Status=="Not_Active"):
                      self.Result = "Passed"
                      self.Color=[[black,black,black,black],[black,black,black,green]]
                      self.Data=[[self.DTC,self.Status,str1,"Passed"]]
                  else:
                      self.Result = "Failed"
                      self.Color=[[black,black,black,black],[black,black,black,red]]
                      self.Data=[[self.DTC,self.Status,str1,"Failed"]]
                      
                  self.str= "DTC " + self.DTC  + " is in " + str1 + " State."
                  print self.str
              
              
              elif int(self.Response[0],16) == int('0x7f',16):
                  self.Response_Code = 'Negative Response'
                  self.Result='Failed'
              else:
                  self.Response_Code = 'No response'
                  self.Result='Failed'
              
              ```
          - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
            - attr: State=PrototypeInstance
            - param `Attributes` (in=True out=False) = `{u'NameInReport': u'Check DTC Status'}`
          - `Report.AddTable` **AddTable**
          - `Report.AddText` **AddText**
