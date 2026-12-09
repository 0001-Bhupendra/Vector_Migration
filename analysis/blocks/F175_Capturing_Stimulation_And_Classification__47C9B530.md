# F175_Capturing_Stimulation_And_Classification

Source: `47C9B530-B073-42D4-94C1-C87CE04A1BF4.tbx`

- `MetaTemplate.Frame` **F175_Capturing_Stimulation_And_Classification**
  - condition: `self.XCP_sys_a2l == []`
  - condition: `self.XCP_sys_a2l == []`
  - condition: `self.XCP_sys_a2l == []`
  - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
  - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
  - attr: State=MetaTemplate
  - `MainLibrary.Serial` **Stimulation_And_Evaluation**
    - condition: `self.XCP_sys_a2l == []`
    - condition: `self.XCP_sys_a2l == []`
    - condition: `self.XCP_sys_a2l == []`
    - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
    - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
    - `Report.AddTreeNodeExtended` **Stimulation_And_Evaluation**
      - condition: `self.XCP_sys_a2l == []`
      - condition: `self.XCP_sys_a2l == []`
      - condition: `self.XCP_sys_a2l == []`
      - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
      - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
      - `Report.AddTreeNodeExtended` **Stimulation**
        - condition: `self.XCP_sys_a2l == []`
        - condition: `self.XCP_sys_a2l == []`
        - `MainLibrary.Serial` **Stimulation**
          - condition: `self.XCP_sys_a2l == []`
          - condition: `self.XCP_sys_a2l == []`
          - `Report.AddText` **Stimulation**
          - `Standard.LibraryLinkBlock` **StartCapture** -> `XIL API Convenience.StartCapture`
          - `MainLibrary.IfThenElse` **IfThenElse**
            - condition: `self.XCP_sys_a2l == []`
            - condition: `self.XCP_sys_a2l == []`
            - condition: `self.XCP_sys_a2l == []`
            - `Operation` **Operation**
            - `Standard.LibraryLinkBlock` **StartMeasurementAndRecording** -> `ControlDesk Access.StartMeasurementAndRecording`
          - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `1`
          - `MetaTemplate.FormalBlockSlot` **Stimulate**
          - `Standard.LibraryLinkBlock` **Wait1** -> `BCM Common Library.Wait`
            - param `Time` (in=True out=True) = `1`
          - `Standard.LibraryLinkBlock` **StopCapture** -> `XIL API Convenience.StopCapture`
          - `MainLibrary.IfThenElse` **IfThenElse1**
            - condition: `self.XCP_sys_a2l == []`
            - condition: `self.XCP_sys_a2l == []`
            - condition: `self.XCP_sys_a2l == []`
            - `Operation` **Operation**
            - `Standard.LibraryLinkBlock` **StopMeasurementAndRecording** -> `ControlDesk Access.StopMeasurementAndRecording`
      - `Report.AddTreeNodeExtended` **Evaluation**
        - condition: `self.XCP_sys_a2l == []`
        - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
        - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
        - `MainLibrary.Serial` **Evaluation**
          - condition: `self.XCP_sys_a2l == []`
          - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
          - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
          - `Report.AddText` **Classification**
          - `Standard.LibraryLinkBlock` **GetCaptureResult** -> `XIL API Convenience.GetCaptureResult`
            - param `StopCapturing` (in=1 out=0) = `1`
            - param `WhenFinished` (in=True out=False) = `1`
            - param `CaptureResultMetaData` (in=False out=True) = `{u'DataStopTimeStamps': u'4,99999999906868', u'StartTriggerTimeOut': u'FALSE', u'DataStartTimeStamps': u'0', u'StopTriggerTimeOut': u'FALSE'}`
            - param `OfflineCaptureResultMetaData` (in=True out=False) = `{u'DataStopTimeStamps': u'9,99999999799911', u'StartTriggerTimeOut': u'FALSE', u'DataStartTimeStamps': u'0', u'StopTriggerTimeOut': u'FALSE'}`
          - `Standard.LibraryLinkBlock` **StoreCaptureResultsInDict** -> `BCM Common Library.StoreCaptureResultsInDict`
          - `Standard.LibraryLinkBlock` **AddPlotsToReport** -> `BCM Common Library.AddPlotsToReport`
          - `MainLibrary.Serial` **Serial**
            - condition: `self.XCP_sys_a2l == []`
            - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
            - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
            - param `CaptureResultAll` (in=False out=True) = `{u'XCP_XCP_Event10ms': {u'p_Horn_enaHornWoTerm15': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,...`
            - `MainLibrary.IfThenElse` **IfThenElse**
              - condition: `self.XCP_sys_a2l == []`
              - condition: `self.XCP_sys_a2l == []`
              - condition: `self.XCP_sys_a2l == []`
              - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
              - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
              - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
              - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
              - `Operation` **Operation**
              - `Standard.LibraryLinkBlock` **GetRecordedData** -> `ControlDesk Access.GetRecordedData`
                - param `RecordedData` (in=0 out=1) = `{}`
              - `Report.CreateSubreport` **Recorded XCP Signals**
                - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
                - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
                - `MainLibrary.Serial` **_impl**
                  - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
                  - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
                  - `MainLibrary.Serial` **Grafischer_AutoTrace_Subplots**
                    - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
                    - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
                    - param `Plot` (in=True out=True) = `Subreport`
                    - `MainLibrary.Serial` **_impl1**
                      - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
                      - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
                      - param `xData` (in=True out=True) = `[]`
                      - param `yData` (in=True out=True) = `[]`
                      - param `xyLabels` (in=True out=True) = `[]`
                      - param `Signals` (in=True out=True) = `[u'MCore_bKl15_2_zas']`
                      - param `Data` (in=True out=True) = `{u'MCore_bKl15_2_zas': [u'FALSE', u'FALSE', u'FALSE', u'FALSE', u'FALSE', u'FALSE', u'FALSE', u'FALSE', u'FALSE', u'FALSE', u'FALSE', u'TRUE', u'TRUE', u'TRUE', u'TRUE', u'TRUE', u'TRUE', u'TRUE', u'TRUE', u'TRUE', u'TRUE', u'TRUE'], 'xAxis': [0.05044734631137848, 0.14898204631137849, 0.254746646311...`
                      - param `Raster_XCP` (in=True out=True) = `2ms time synchronous`
                      - `MainLibrary.Exec` **Filtering out CCP and RT captured results**
                        - python:
                          ```python
                          raster = "XCP_"+self.Raster_XCP
                          data = self.CaptureResultAll[raster]
                          #print data
                          self.xData = []
                          self.yData = []
                          self.xyLabels = []
                          self.Data = data
                          self.xData = data['xAxis']
                          #print self.xData
                          
                          signals = data.keys()
                          #print signals
                          signals.remove('xAxis')
                          #print signals
                          self.Signals = signals
                          ```
                      - `MainLibrary.Range` **Range**
                        - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
                        - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
                        - `MainLibrary.Serial` **_impl**
                          - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
                          - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
                          - `MainLibrary.Exec` **Exec**
                            - python:
                              ```python
                              self.yData=[]
                              self.yData = self.Data[self.Current]
                              #self.xyLabels = ['time',self.Current]
                              self.Plot_title = self.Current
                              #print self.yData[0]
                              
                              if str(self.yData[0]) == 'None':
                                  self.Change_0_item = 'Yes'
                              else:
                                  self.Change_0_item = 'No'
                              
                              
                              if type(self.yData[2]) == unicode:
                                  self.Check_XCP_Result_String = 'Yes'
                                  
                              else:
                                  self.Check_XCP_Result_String = 'No'
                              
                              ```
                          - `MainLibrary.IfThenElse` **IfThenElse1** **[DISABLED]**
                            - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
                            - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
                            - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
                            - `MainLibrary.Exec` **Info_to_extract_data_from_Matfile**
                              - python:
                                ```python
                                ###Get MatfilePath name and array name###
                                ##print self.IDF_File
                                
                                import os
                                
                                IDF_path_name = str(self.File)  #convert IDF name to string
                                #print self.File
                                #print IDF_path_name
                                self.MatlabFilePath = IDF_path_name.replace('.idf', '.mat')  #take corresponding matfile path
                                #print self.MatlabFilePath
                                ##print "This is the mat path", self.MatlabFilePath
                                
                                self.MATFile.SetAbsolutePath(self.MatlabFilePath)  #set the path for MATfileData object
                                
                                #AUD 5.4 version has no attribute to get the file name 
                                Path_string = str(self.IDF_File.GetRelativePath())  #to retrieve data from the array element in the matfile
                                self.MatFile_array_name = os.path.basename(Path_string)
                                self.MatFile_array_name = self.MatFile_array_name.replace('.idf', '')
                                ##print "ArrayName",self.MatFile_array_name
                                ```
                            - `MATLABAccess.GetArrayFromMATFile` **GetArrayFromMATFile**
                            - `MainLibrary.Exec` **XYdata_extraction**
                              - python:
                                ```python
                                ###Logic to extract the X and Y axis data###
                                
                                ##print self.MatFile_Data
                                ###This logic is only implemented for XCP signals
                                if type(self.MatFile_Data['X']) == dict and self.MatFile_Data['X']['Raster'] == '2ms time synchronous':   #additional check
                                    self.xData =  self.MatFile_Data['X']['Data']
                                elif type(self.MatFile_Data['X']) == list:
                                    for j in range(0, len(self.MatFile_Data['X'])):
                                        if self.MatFile_Data['X'][j]['Raster'] == 'Hardware Polling [10ms]':
                                            self.xData =  self.MatFile_Data['X'][j]['Data']
                                
                                #check if 1 signal or multiple signals ; 1 signal: dict; multiple signals: list of dict
                                ##print type(self.MatFile_Data['Y'])
                                
                                if type(self.MatFile_Data['Y']) == dict and self.MatFile_Data['Y']['Name'] == self.Current:   #additional check
                                    self.yData = self.MatFile_Data['Y']['Data']
                                ##    print "single"
                                    
                                elif type(self.MatFile_Data['Y']) == list:          #range of data
                                    for i in range(0, len(self.MatFile_Data['Y'])):
                                        if self.MatFile_Data['Y'][i]['Name'] == self.Current:
                                            self.yData = self.MatFile_Data['Y'][i]['Data']
                                            print self.Current, self.yData[0]
                                ##    print "Multiple"
                                else:
                                    pass
                                
                                ##print "success"
                                
                                #Below code to changethe string values in Result_Dict_XCP to integer; xaxis not changed as it remains common
                                self.Result_Dict_XCP['Hardware Polling [10ms]'][self.Current] = self.yData
                                
                                
                                ```
                            - `Operation` **Operation**
                          - `MainLibrary.IfThenElse` **IfThenElse2**
                            - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
                            - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
                            - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
                            - `MainLibrary.Exec` **Info_to_extract_data_from_Matfile**
                              - python:
                                ```python
                                ###Get MatfilePath name and array name###
                                
                                
                                import os
                                
                                IDF_path_name = str(self.File)  #convert IDF name to string
                                #print self.File
                                #print IDF_path_name
                                self.MatlabFilePath = IDF_path_name.replace('.idf', '.mat')  #take corresponding matfile path
                                #print self.MatlabFilePath
                                #print "This is the mat path", self.MatlabFilePath
                                
                                self.MATFile.SetAbsolutePath(self.MatlabFilePath)  #set the path for MATfileData object
                                
                                self.MatFile_array_name = os.path.splitext(os.path.basename(self.MatlabFilePath))[0]
                                
                                #print self.MatFile_array_name
                                ```
                            - `MATLABAccess.GetArrayFromMATFile` **GetArrayFromMATFile**
                            - `MainLibrary.Exec` **XYdata_extraction**
                              - python:
                                ```python
                                ###Logic to extract the X and Y axis data###
                                
                                ##print self.MatFile_Data
                                ###This logic is only implemented for XCP signals
                                self.xData=[]
                                if str(type(self.MatFile_Data['X'])) == "<type 'dict'>" and self.MatFile_Data['X']['Raster'] == '2ms time synchronous':   #additional check
                                    self.xData =  self.MatFile_Data['X']['Data']
                                elif type(self.MatFile_Data['X']) == list:
                                    for j in range(0, len(self.MatFile_Data['X'])):
                                        if self.MatFile_Data['X'][j]['Raster'] == 'Hardware Polling [10ms]':
                                            self.xData =  self.MatFile_Data['X'][j]['Data']
                                elif str(type(self.MatFile_Data['X'])) == "<type 'dict'>" and self.MatFile_Data['X']['Raster'] == u'Hardware Polling [10ms]':   #additional check
                                    self.xData =  self.MatFile_Data['X']['Data']
                                
                                #check if 1 signal or multiple signals ; 1 signal: dict; multiple signals: list of dict
                                #print type(self.MatFile_Data['Y'])
                                
                                if str(type(self.MatFile_Data['Y'])) == "<type 'dict'>" and self.MatFile_Data['Y']['Name'] == self.Current:   #additional check
                                    self.yData = self.MatFile_Data['Y']['Data']
                                ##    print "single"
                                    
                                elif str(type(self.MatFile_Data['Y'])) == "<type 'list'>":          #range of data
                                    for i in range(0, len(self.MatFile_Data['Y'])):
                                        if self.MatFile_Data['Y'][i]['Name'] == self.Current:
                                            self.yData = self.MatFile_Data['Y'][i]['Data']
                                            #print self.Current, self.yData[0]
                                ##    print "Multiple"
                                else:
                                    pass
                                
                                ##print "success"
                                if self.Change_0_item == 'Yes':
                                    self.yData[0] = self.yData[2]
                                
                                
                                #Below code to changethe string values in Result_Dict_XCP to integer; xaxis not changed as it remains common
                                raster = "XCP_"+self.Raster_XCP
                                self.Result_Dict_XCP[raster][self.Current] = self.yData
                                
                                
                                
                                
                                ```
                            - `MainLibrary.Exec` **Exec1** **[DISABLED]**
                              - python:
                                ```python
                                import os
                                
                                file_1 = self.File
                                file_2 = file_1.replace('.idf', '.mat')
                                
                                #file_2 = self.MatlabFilePath
                                print file_1
                                os.remove(str(file_1))
                                print file_2
                                os.remove(str(file_2))
                                ```
                            - `MainLibrary.Exec` **Exec1**
                              - python:
                                ```python
                                import os
                                
                                file_1 = self.File
                                
                                
                                #os.remove(str(file_1))
                                ```
                          - `Report.Add2DPlot` **Add2DPlot**
                      - `MainLibrary.Exec` **tempDaten loeschen1**
                        - python:
                          ```python
                          
                          self.xData = []
                          self.yData = []
                          self.xyLabels = []
                          
                          
                          
                          
                          ```
                - `Report.AddTable` **AddTable**
          - `MetaTemplate.FormalBlockSlot` **ExpectedResult**
