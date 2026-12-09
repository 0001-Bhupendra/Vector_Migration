# DTC_Mat_And_DeMat_Time_Measurement

Source: `1300CA65-86BC-4FA0-A30A-2B7262F48A1D.tbx`

- `MainLibrary.Serial` **DTC_Mat_And_DeMat_Time_Measurement**
  - condition: `self.Mat_Or_DeMat_Time == 'Maturation_Time'`
  - condition: `(_AD_.TestFailedBit == "0")and(_AD_.TimeOut <= self.QualificationTime+10.0)`
  - condition: `(_AD_.DTC_active == '00') `
  - condition: `(_AD_.TestFailedBit == "1")and(_AD_.TimeOut <= self.QualificationTime+10.0)`
  - condition: `(_AD_.DTC_active == '00') `
  - param `Time_Value` (in=True out=True) = `0.0`
  - param `Tolerance` (in=True out=True) = `0.0`
  - `MainLibrary.Serial` **Serial**
    - condition: `self.Mat_Or_DeMat_Time == 'Maturation_Time'`
    - condition: `(_AD_.TestFailedBit == "0")and(_AD_.TimeOut <= self.QualificationTime+10.0)`
    - condition: `(_AD_.DTC_active == '00') `
    - condition: `(_AD_.TestFailedBit == "1")and(_AD_.TimeOut <= self.QualificationTime+10.0)`
    - condition: `(_AD_.DTC_active == '00') `
    - `MainLibrary.ExecFile` **ExecFile**
      - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_DTC_Config.py`
    - `MainLibrary.Exec` **DTC_Info1**
      - python:
        ```python
        Info = DTC_config[self.DTC_id]
        
        #print Info
        
        DTC_Dict = Info['ID_Active']
        DTC = DTC_Dict.keys()
        
        self.DTC_ID = DTC[0]
        
        #print self.DTC
        #print type(DTC[0])
        ```
    - `MainLibrary.Serial` **Diag_DTC_Mat_and_DeMatTime_Measurement1**
      - condition: `self.Mat_Or_DeMat_Time == 'Maturation_Time'`
      - condition: `(_AD_.TestFailedBit == "0")and(_AD_.TimeOut <= self.QualificationTime+10.0)`
      - condition: `(_AD_.DTC_active == '00') `
      - condition: `(_AD_.TestFailedBit == "1")and(_AD_.TimeOut <= self.QualificationTime+10.0)`
      - condition: `(_AD_.DTC_active == '00') `
      - param `DTC` (in=True out=True) = `0x909002`
      - param `Mat_Or_DeMat_Time` (in=True out=True) = `Maturation_Time`
      - param `Time_Value` (in=True out=True) = `4.7`
      - param `Operator` (in=True out=True) = `LessThan`
      - param `Tolerance` (in=True out=True) = `0.1`
      - `MainLibrary.Serial` **_impl**
        - condition: `self.Mat_Or_DeMat_Time == 'Maturation_Time'`
        - condition: `(_AD_.TestFailedBit == "0")and(_AD_.TimeOut <= self.QualificationTime+10.0)`
        - condition: `(_AD_.DTC_active == '00') `
        - condition: `(_AD_.TestFailedBit == "1")and(_AD_.TimeOut <= self.QualificationTime+10.0)`
        - condition: `(_AD_.DTC_active == '00') `
        - param `Diag_Req` (in=True out=True) = `[u'0x19', u'0x06', u'0x90', u'0x90', u'0x02', u'0xff']`
        - param `DTC_active` (in=True out=True) = `0x2f`
        - param `evaluation` (in=True out=True) = `Passed`
        - param `Actual_Qualification_Time` (in=True out=True) = `2.121000051498413`
        - param `TestFailedBit` (in=True out=True) = `1`
        - param `ConfirmedBit` (in=True out=True) = `1`
        - param `TimeOut` (in=True out=True) = `2.117000102996826`
        - param `Time_Init` (in=True out=True) = `1612248229.432`
        - param `Float1` (in=True out=True) = `0.0`
        - param `QualificationTime` (in=True out=True) = `0.0`
        - `MainLibrary.Exec` **Exec**
          - python:
            ```python
            print self.DTC
            import time
            import pythoncom
            self.Diag_Req = [] 
            
            self.Diag_Req.append(u'0x19')
            self.Diag_Req.append(u'0x06')
            self.Diag_Req.append('0x'+self.DTC[2:4])
            self.Diag_Req.append('0x'+self.DTC[4:6])
            self.Diag_Req.append('0x'+self.DTC[6:8])
            self.Diag_Req.append(u'0xff')
            
            self.Time_Init = 0
            self.Time_Init = time.time()
            
            #print self.Diag_Req
            
            
            
                
            ```
        - `MainLibrary.IfThenElse` **IfThenElse1**
          - condition: `self.Mat_Or_DeMat_Time == 'Maturation_Time'`
          - condition: `(_AD_.TestFailedBit == "0")and(_AD_.TimeOut <= self.QualificationTime+10.0)`
          - condition: `(_AD_.DTC_active == '00') `
          - condition: `self.Mat_Or_DeMat_Time == 'Maturation_Time'`
          - condition: `self.Mat_Or_DeMat_Time == 'Maturation_Time'`
          - condition: `(_AD_.TestFailedBit == "0")and(_AD_.TimeOut <= self.QualificationTime+10.0)`
          - condition: `(_AD_.DTC_active == '00') `
          - condition: `(_AD_.TestFailedBit == "1")and(_AD_.TimeOut <= self.QualificationTime+10.0)`
          - condition: `(_AD_.DTC_active == '00') `
          - condition: `(_AD_.TestFailedBit == "1")and(_AD_.TimeOut <= self.QualificationTime+10.0)`
          - condition: `(_AD_.DTC_active == '00') `
          - `MainLibrary.Repeat` **Repeat**
            - condition: `(_AD_.TestFailedBit == "0")and(_AD_.TimeOut <= self.QualificationTime+10.0)`
            - condition: `(_AD_.TestFailedBit == "0")and(_AD_.TimeOut <= self.QualificationTime+10.0)`
            - `MainLibrary.Serial` **Diag_GenerService**
              - param `Diag_Request` (in=True out=True) = `[u'0x19', u'0x06', u'0x08', u'0x84', u'0x15', u'0xff']`
              - param `Diag_Response` (in=False out=True) = `[]`
              - `RemoteDiagnosticsCOM.SyncHexService` **SyncHexService** **[DISABLED]**
              - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
                - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
                - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
                - param `PDU` (in=1 out=0) = `[u'0x22', u'0x20', u'0x23']`
              - `MainLibrary.Exec` **GetResponseData**
                - python:
                  ```python
                  self.Diag_Response = []
                  self.DTC_active = ' '
                  
                  #print 'start'
                  
                  x = self.Result_Data
                  y = x['Responses']
                  y = y[0]
                  ResultData = y['RESPONSE_PDU'] # 258 bytes of data
                  
                  #print ResultData
                  ResultData_List = []
                  
                  for x in ResultData:
                      ResultData_List.append(x)
                      
                  print ResultData_List
                  
                  #y1 = str(hex(ResultData_List[5]))
                  
                  
                  try:
                      self.DTC_active = str(hex(ResultData_List[5]))
                  except IndexError:
                      self.DTC_active = str(hex(ResultData_List[0]))
                  
                  #print self.DTC_active
                  
                  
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
                
                if self.DTC_active == '00':
                    print 'Negative Response'
                else:
                    DTCStatByte = decToBin(int(self.DTC_active,16))
                    
                #print DTCStatByte
                
                if self.DTC_active == '00' or self.DTC_active == '7f':
                    pass
                else:
                    length = 0
                    length = len(DTCStatByte)
                    #print length
                    self.TestFailedBit = DTCStatByte[length-1]
                    #print self.TestFailedBit
                    self.ConfirmedBit = DTCStatByte[length-4]
                    #print self.ConfirmedBit
                
                
                self.TimeOut=0
                self.TimeOut = time.time() - self.Time_Init
                ```
          - `MainLibrary.IfThenElse` **IfThenElse**
            - condition: `(_AD_.DTC_active == '00') `
            - condition: `(_AD_.DTC_active == '00') `
            - condition: `(_AD_.DTC_active == '00') `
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
                  if int(self.Actual_Qualification_Time * 10)/10.0 >= int(QualificationTime_Min * 10)/10.0 and int(self.Actual_Qualification_Time * 10)/10.0 <= int(QualificationTime_Max * 10)/10.0 and self.DTC_active != '00':
                      print 'Passed'
                      self.evaluation = 'Passed'
                  else:
                      print 'Failed'
                      self.evaluation = 'Failed'
              else:
                  if int(self.Actual_Qualification_Time * 10)/10.0 <= int(self.QualificationTime * 10)/10.0 and self.DTC_active != '00':
                      print 'Passed'
                      self.evaluation = 'Passed'
                  else:
                      print 'Failed'
                      self.evaluation = 'Failed'
              ```
          - `MainLibrary.Serial` **Report_Generation**
            - param `Spalten` (in=True out=True) = `['Zeit [sec]', 'DTC Code', 'Expected DTC Maturation Time', 'Expected DTC Maturation Time_Min', 'Expected DTC Maturation Time_Max', 'Actual DTC Maturation Time']`
            - param `Daten` (in=True out=True) = `[['327.934', u'0x909002', '4.7', '4.6', '4.8', '2.1']]`
            - param `Farben` (in=True out=True) = `[[(0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0)], [(0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 128, 0)]]`
            - `MainLibrary.Exec` **ReportText**
              - python:
                ```python
                self.Spalten = []
                self.Farben = []
                self.Daten = []
                
                #print _AD_.EvaluationResult
                #Spalten
                ##self.Spalten = ['Zeit [sec]','Expected Diag Response', 'Actual Diag Response']
                self.Spalten = ['Zeit [sec]', 'DTC Code','Expected DTC Maturation Time','Expected DTC Maturation Time_Min', 'Expected DTC Maturation Time_Max','Actual DTC Maturation Time']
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
          - `MainLibrary.Repeat` **Repeat**
            - condition: `(_AD_.TestFailedBit == "1")and(_AD_.TimeOut <= self.QualificationTime+10.0)`
            - condition: `(_AD_.TestFailedBit == "1")and(_AD_.TimeOut <= self.QualificationTime+10.0)`
            - `MainLibrary.Serial` **Diag_GenerService**
              - param `Diag_Request` (in=True out=True) = `[u'0x19', u'0x06', u'0x08', u'0x84', u'0x15', u'0xff']`
              - param `Diag_Response` (in=False out=True) = `[]`
              - `RemoteDiagnosticsCOM.SyncHexService` **SyncHexService** **[DISABLED]**
              - `Standard.LibraryLinkBlock` **DirectExecuteHexService** -> `ControlDesk Access.DirectExecuteHexService`
                - param `PlatformName` (in=1 out=0) = `ECUDiagnostics`
                - param `ActiveLogicalLinkShortName` (in=1 out=0) = `LL_AllUDSSyste`
                - param `PDU` (in=1 out=0) = `[u'0x22', u'0x20', u'0x23']`
              - `MainLibrary.Exec` **GetResponseData**
                - python:
                  ```python
                  self.Diag_Response = []
                  self.DTC_active = ' '
                  
                  #print 'start'
                  
                  x = self.Result_Data
                  y = x['Responses']
                  y = y[0]
                  ResultData = y['RESPONSE_PDU'] # 258 bytes of data
                  
                  #print ResultData
                  ResultData_List = []
                  
                  for x in ResultData:
                      ResultData_List.append(x)
                      
                  print ResultData_List
                  
                  #y1 = str(hex(ResultData_List[5]))
                  
                  
                  try:
                      self.DTC_active = str(hex(ResultData_List[5]))
                  except IndexError:
                      self.DTC_active = str(hex(ResultData_List[0]))
                  
                  #print self.DTC_active
                  
                  
                  ```
            - `MainLibrary.Exec` **Exec1**
              - python:
                ```python
                import time
                self.TestFailedBit = '1'
                self.ConfirmedBit = '0'
                
                def decToBin(n):
                    if n==0:
                        return ''
                    else:
                        return decToBin(n/2) + str(n%2)
                
                if self.DTC_active == '00':
                    print 'Negative Response'
                else:
                    DTCStatByte = decToBin(int(self.DTC_active,16))
                    
                #print DTCStatByte
                
                if self.DTC_active == '00' or self.DTC_active == '7f':
                    pass
                else:
                    length = 0
                    length = len(DTCStatByte)
                    #print length
                    self.TestFailedBit = DTCStatByte[length-1]
                    #print self.TestFailedBit
                    self.ConfirmedBit = DTCStatByte[length-4]
                    #print self.ConfirmedBit
                
                self.TimeOut=0
                self.TimeOut = time.time() - self.Time_Init
                ```
          - `MainLibrary.IfThenElse` **IfThenElse**
            - condition: `(_AD_.DTC_active == '00') `
            - condition: `(_AD_.DTC_active == '00') `
            - condition: `(_AD_.DTC_active == '00') `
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
                  if int(self.Actual_Qualification_Time * 10)/10.0 >= int(QualificationTime_Min * 10)/10.0 and int(self.Actual_Qualification_Time * 10)/10.0 <= int(QualificationTime_Max * 10)/10.0 and self.DTC_active != '00':
                      print 'Passed'
                      self.evaluation = 'Passed'
                  else:
                      print 'Failed'
                      self.evaluation = 'Failed'
              else:
                  if int(self.Actual_Qualification_Time * 10)/10.0 <= int(self.QualificationTime * 10)/10.0 and self.DTC_active != '00':
                      print 'Passed'
                      self.evaluation = 'Passed'
                  else:
                      print 'Failed'
                      self.evaluation = 'Failed'
              ```
          - `MainLibrary.Serial` **Report_Generation**
            - param `Spalten` (in=True out=True) = `['Zeit [sec]', 'DTC Code', 'Expected DTC Qualification Time', 'Expected DTC Qualification Time_Min', 'Expected DTC Qualification Time_Max', 'Actual DTC Qualification Time']`
            - param `Daten` (in=True out=True) = `[['424.946', u'0x909002', '0.0', '-0.1', '0.1', 'DTC Not Active']]`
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
                self.Spalten = ['Zeit [sec]', 'DTC Code','Expected DTC DeMaturation Time','Expected DTC DeMaturation Time_Min', 'Expected DTC DeMaturation Time_Max','Actual DTC DeMaturation Time']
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
                	if self.TestFailedBit == '1':
                		self.Daten = [['%.3f' % (time.time()-SequenceStartTime),'%s'%self.DTC,'%.1f' % (int(self.QualificationTime*10)/10.0),'%.1f' % (int(QualificationTime_Min*10)/10.0),'%.1f' % (int(QualificationTime_Max*10)/10.0),'DTC Not Passive']]
                	else:
                		self.Daten = [['%.3f' % (time.time()-SequenceStartTime),'%s'%self.DTC,'%.1f' % (int(self.QualificationTime*10)/10.0),'%.1f' % (int(QualificationTime_Min*10)/10.0),'%.1f' % (int(QualificationTime_Max*10)/10.0),'%.1f' %(int(self.Actual_Qualification_Time*10)/10.0)]]
                ```
            - `Report.AddTable` **AddTable**
            - `MetaTemplate.Frame` **AddEvaluationResult1** -> `Test Builder.AddVerdict`
              - attr: State=PrototypeInstance
              - param `Attributes` (in=True out=False) = `{}`
              - param `Message` (in=True out=False) = `AddEvaluationResult "AddEvaluationResult1"`
