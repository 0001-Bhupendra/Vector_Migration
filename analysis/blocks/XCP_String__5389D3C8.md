# XCP_String

Source: `5389D3C8-3364-42E4-A7C3-ED8C2EF8F881.tbx`

- `MainLibrary.Serial` **XCP_String**
  - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
  - `MainLibrary.Range` **Range**
    - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
    - `MainLibrary.Serial` **_Impl**
      - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
      - `MainLibrary.Exec` **aktuellesSignalBestimmen**
        - python:
          ```python
          #print self.CaptureSignale
          
          
          self.aktuellesSignal = self.Current
          
          
          #print '***************************************'
          #print '***************************************'
          #print self.aktuellesSignal
          #print '***************************************'
          #print '***************************************'
          ```
      - `MainLibrary.Exec` **Exec**
        - python:
          ```python
          self.xData = []
          self.yData=[]
          self.Check_XCP_Result_String = ''
          self.xData =  self.CaptureResult_CCP['xAxis']
          self.yData = self.CaptureResult_CCP[self.aktuellesSignal]
          
          ##########Logic to check if XCP result is a string value##############
          ##print type(self.yData[0])
          
          if type(self.yData[0]) == unicode:
              self.Check_XCP_Result_String = 'Yes'
              
          else:
              self.Check_XCP_Result_String = 'No'
              
          ##print self.Check_XCP_Result_String
          ```
      - `MainLibrary.IfThenElse` **IfThenElse1**
        - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
        - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
        - condition: `_AD_.Check_XCP_Result_String == 'Yes'`
        - `MainLibrary.Exec` **Info_to_extract_data_from_Matfile**
          - python:
            ```python
            ###Get MatfilePath name and array name###
            ##print self.IDF_File
            
            import os
            
            IDF_path_name = str(self.IDF_File)  #convert IDF name to string
            
            ##print IDF_path_name
            self.MatlabFilePath = IDF_path_name.replace('.idf', '.mat')  #take corresponding matfile path
            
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
                    if self.MatFile_Data['X'][j]['Raster'] == '2ms time synchronous':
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
            self.Result_Dict_XCP['XCP_2ms time synchronous'][self.Current] = self.yData
            
            
            ```
        - `Operation` **Operation**
      - `Report.Add2DPlot` **Add2DPlot**
      - `MainLibrary.Sleep` **Half_Sec**
      - `MainLibrary.Exec` **xData negitive points removal**
        - python:
          ```python
          self.xData = []
          self.yData = []
          self.xyLabels = []
          ```
