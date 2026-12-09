# Check_DTC_Status

Source: `E5A048CD-8456-4CEC-8394-E3C77EC09669.tbx`

- `MainLibrary.Serial` **Check_DTC_Status**
  - condition: `self.Response_Code == 'No response'`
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
            DTC_master.write("DTC_ID : [")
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
                DTC_master.write("]\n")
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
