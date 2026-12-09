# No_DTC_Present

Source: `0000EFE8-3213-48C6-BE06-F7E6291DFEB2.tbx`

- `MainLibrary.Serial` **No_DTC_Present**
  - condition: `self.Response_Code == 'No response'`
  - `MainLibrary.Serial` **Serial1**
    - condition: `self.Response_Code == 'No response'`
    - param `DTCs` (in=True out=False) = `{}`
    - `MainLibrary.Serial` **_impl**
      - condition: `self.Response_Code == 'No response'`
      - param `Request` (in=False out=True) = `['0x19', '0x2', '0x9']`
      - param `Response` (in=False out=True) = `['0x59', '0x2', '0xff', '0xc4', '0x27', '0x68', '0x2f', '0xc4', '0x33', '0x87', '0x2f', '0xd4', '0x14', '0x9', '0x2f', '0xda', '0x22', '0x47', '0x2f', '0x90', '0xd', '0x12', '0x2f', '0x90', '0x1d', '0x12', '0x2f', '0x90', '0x48', '0x13', '0x2f', '0x90', '0x48', '0x21', '0x2f', '0x90', '0x52', '0x64'...`
      - param `Result` (in=False out=True) = `Failed`
      - param `Request_PDU` (in=True out=False) = `[u'0x19', u'0x02', u'0x01']`
      - param `Expected_DTCs` (in=False out=True) = `{'0x909002': '0x2F'}`
      - param `Actual_DTCs` (in=False out=True) = `{'0x906164': '0x2f', '0x905814': '0x2f', '0x906064': '0x2f', '0x930b23': '0x2f'}`
      - param `Platform` (in=False out=True) = `ECUDiagnostics`
      - param `LogicalLink` (in=False out=True) = `LL_AllUDSSyste`
      - param `Response_Code` (in=False out=True) = `Positive Response`
      - param `NRC` (in=False out=True) = `0x13`
      - param `DTCs_WithOutBindOut` (in=False out=True) = `{'0x906164': '0x2f', '0x905814': '0x2f', '0x906064': '0x2f', '0x930b23': '0x2f'}`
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
                DTC_To_Check = Expected_DTCs_temp
                print DTC_To_Check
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
          - param `Data` (in=True out=True) = `[['285.524', "['0x905970', '0xc42768', '0x905564', '0x904821', '0xda2247', '0x907c96', '0x907111', '0xc43387', '0x901d12', '0xd41409', '0x904813', '0x905264', '0x900d12']", "{'0x930b23': '0x2F'}", "{'0x905814': '0x2f', '0x930b23': '0x2f', '0x906164': '0x2f', '0x906064': '0x2f'}", 'Failed']]`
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
