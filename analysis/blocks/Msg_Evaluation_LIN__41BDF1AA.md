# Msg_Evaluation_LIN

Source: `41BDF1AA-6445-4F71-87AC-11B58C6D0C36.tbx`

- `MainLibrary.Serial` **Msg_Evaluation_LIN**
  - condition: `self.Msg_present_on_LIN_BUS == []`
  - condition: `self.Verdict_counter == 0`
  - condition: `self.Msg_absent_on_LIN_BUS == []`
  - condition: `self.Verdict_counter == 0`
  - param `Msg_present_on_LIN_BUS` (in=True out=True) = `[]`
  - param `Msg_absent_on_LIN_BUS` (in=True out=True) = `[]`
  - `MainLibrary.Serial` **_impl**
    - condition: `self.Msg_present_on_LIN_BUS == []`
    - condition: `self.Verdict_counter == 0`
    - condition: `self.Msg_absent_on_LIN_BUS == []`
    - condition: `self.Verdict_counter == 0`
    - param `data` (in=True out=True) = `[['11047.6731527', 'L5', '12', 'Rx', '8', '00', '68', '09', '00', '00', '00', '00', '21', 'checksum', '=', 'DA'], ['11047.6807592', 'L5', '14', 'Tx', '3', '00', '00', '00', 'checksum', '=', 'EB'], ['11047.6931230', 'L5', '12', 'Rx', '8', '00', '68', '09', '00', '00', '00', '00', '21', 'checksum', '=...`
    - param `File_log` (in=True out=True) = `date Tue Jun 22 14:37:25 2021 base hex  timestamps absolute no internal events logged // version 8.2.0 // 11047.644744,14:37:26:022326,22-Jun-21,EVENT,MonitorStart,Platform // 11047.653347,14:37:26:035326,22-Jun-21,EVENT,SyncStart 11047.6731527 L5 12 Rx 8 00 68 09 00 00 00 00 21 checksum = DA 11047....`
    - param `Msg_present_on_LIN_BUS` (in=True out=True) = `[u'58B', u'suhas', u'chai']`
    - param `Msg_on_BUS` (in=True out=True) = `['12', '14', '12', '14', '12', '14', '12', '14', '12', '14', '12', '14', '12', '14', '12', '14', '12', '14', '12', '14', '12', '14', '12', '14', '12', '14', '12', '14', '12', '14', '12', '14', '12', '14', '12', '14', '12', '14', '12', '14', '12', '14', '12', '14', '12', '14', '12', '14', '12', '14',...`
    - param `Msg_absent_on_LIN_BUS` (in=True out=True) = `[u'58B', u'suhas', u'chai']`
    - `MainLibrary.Exec` **_get_list_from_Logged_file**
      - python:
        ```python
        import numpy as np
        import matplotlib.pyplot as plt
        path = self.LIN_log_Path
        #print path
        f = open(path)
        self.File_log = f.read()
        f.close()
        li = []
        #print self.File_log
        
        def Convert(string): 
            li.append(string.split("\n"))
            #li = list(string.split("\n")) 
            return li 
            
        data2 = []
        
        data3 = (Convert(self.File_log))
        #print self.File_log
        #print data3
        
        data4 = data3[0]
        #print data4
        data2 = data4[6:]
        
        #print data2
        self.data = []
        self.Msg_on_BUS = []
        split_data = []
        split_data_list = []
        
        for row in data2:
            split_data = row.split(" ")
            split_data_list.append(split_data)
        
        #print len(split_data_list)
        
        for x in split_data_list:
            if x[0] != "//":
                self.data.append(x)
        
        #print len(self.data)
        #print self.data
        
        for row in self.data:
            if len(row)>2:
                if (row[3]=='Rx') or (row[3]=='Tx'):
                    self.Msg_on_BUS.append(row[2])
        
        #print self.Msg_on_BUS
        ```
    - `MainLibrary.Serial` **_evaluate_msg_present**
      - condition: `self.Msg_present_on_LIN_BUS == []`
      - condition: `self.Verdict_counter == 0`
      - param `Result_List` (in=True out=True) = `[[u'FSdata_LIN8:0x23', 'present', 'absent'], [u'RLSData_LIN8:0x29', 'present', 'absent'], [u'SoSe_LIN8:0x32', 'present', 'absent'], [u'ComToRLS_LIN8:0x26', 'present', 'absent'], [u'RLSCfgData_LIN8:0x1D', 'present', 'absent'], [u'NBCToWSM_LIN8:0x28', 'present', 'absent'], [u'WSM_STATUS_LIN8:0x33', 'p...`
      - param `Color_List` (in=True out=True) = `[[(0, 0, 0), (0, 0, 0), (0, 0, 0)], [(0, 0, 0), (0, 0, 0), (255, 0, 0)], [(0, 0, 0), (0, 0, 0), (255, 0, 0)], [(0, 0, 0), (0, 0, 0), (255, 0, 0)], [(0, 0, 0), (0, 0, 0), (255, 0, 0)], [(0, 0, 0), (0, 0, 0), (255, 0, 0)], [(0, 0, 0), (0, 0, 0), (255, 0, 0)], [(0, 0, 0), (0, 0, 0), (255, 0, 0)]]`
      - param `Verdict_counter` (in=True out=True) = `7`
      - `MainLibrary.Exec` **Exec**
        - python:
          ```python
          self.Color_List=[[black,black,black]]
          self.Result_List=[]
          self.Verdict_counter = 0
          ```
      - `MainLibrary.IfThenElse` **IfThenElse**
        - condition: `self.Msg_present_on_LIN_BUS == []`
        - condition: `self.Msg_present_on_LIN_BUS == []`
        - condition: `self.Msg_present_on_LIN_BUS == []`
        - condition: `self.Verdict_counter == 0`
        - condition: `self.Verdict_counter == 0`
        - `Operation` **Operation**
        - `MainLibrary.Range` **Range**
          - param `Verdict` (in=True out=True) = `Failed`
          - param `Msg` (in=True out=True) = `0x33 is absent on bus`
          - param `Result` (in=True out=True) = `[u'WSM_STATUS_LIN8:0x33', 'present', 'absent']`
          - param `Color` (in=True out=True) = `[(0, 0, 0), (0, 0, 0), (255, 0, 0)]`
          - `MainLibrary.Exec` **Exec**
            - python:
              ```python
              x = BCM_Msg_ID[self.Current]
              
              if x in self.Msg_on_BUS:
                  self.Msg = x+' present on bus'
                  self.Verdict = 'Passed'
                  self.Result = [self.Current+':'+x,'present','present']
                  self.Color = [black,black,green]
                  self.Verdict_counter = self.Verdict_counter+0
              else:
                  self.Msg = x+ ' is absent on bus'
                  self.Verdict = 'Failed'
                  self.Result = [self.Current+':'+x,'present','absent']
                  self.Color = [black,black,red]
                  self.Verdict_counter = self.Verdict_counter+1
              ```
          - `MainLibrary.Exec` **Exec1**
            - python:
              ```python
              r = self.Result
              
              self.Result_List.append(r)
              
              c = self.Color
              
              self.Color_List.append(c)
              ```
        - `Report.AddTable` **AddTable**
        - `MainLibrary.IfThenElse` **IfThenElse1**
          - condition: `self.Verdict_counter == 0`
          - condition: `self.Verdict_counter == 0`
          - condition: `self.Verdict_counter == 0`
          - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
            - attr: State=PrototypeInstance
            - param `Attributes` (in=True out=False) = `{}`
          - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
            - attr: State=PrototypeInstance
            - param `Attributes` (in=True out=False) = `{}`
    - `MainLibrary.Serial` **_evaluate_msg_absent**
      - condition: `self.Msg_absent_on_LIN_BUS == []`
      - condition: `self.Verdict_counter == 0`
      - param `Result_List` (in=True out=True) = `[]`
      - param `Color_List` (in=True out=True) = `[[(0, 0, 0), (0, 0, 0), (0, 0, 0)]]`
      - param `Verdict_counter` (in=True out=True) = `0`
      - `MainLibrary.Exec` **Exec**
        - python:
          ```python
          self.Color_List=[[black,black,black]]
          self.Result_List=[]
          self.Verdict_counter = 0
          ```
      - `MainLibrary.IfThenElse` **IfThenElse**
        - condition: `self.Msg_absent_on_LIN_BUS == []`
        - condition: `self.Msg_absent_on_LIN_BUS == []`
        - condition: `self.Msg_absent_on_LIN_BUS == []`
        - condition: `self.Verdict_counter == 0`
        - condition: `self.Verdict_counter == 0`
        - `Operation` **Operation**
        - `MainLibrary.Range` **Range**
          - param `Verdict` (in=True out=True) = `Failed`
          - param `Msg` (in=True out=True) = `652 present on bus`
          - param `Result` (in=True out=True) = `['VCU_HVAC_CONTROL:652', 'absent', 'present']`
          - param `Color` (in=True out=True) = `[(0, 0, 0), (0, 0, 0), (255, 0, 0)]`
          - `MainLibrary.Exec` **Exec**
            - python:
              ```python
              x = BCM_Msg_ID[self.Current]
              
              #print x
              if x in self.Msg_on_BUS:
                  self.Msg = x+' present on bus'
                  self.Verdict = 'Failed'
                  self.Color = [black,black,red]
                  self.Result = [self.Current+':'+x,'absent','present']
                  self.Verdict_counter = self.Verdict_counter+1
              
              else:
                  self.Msg = x+ ' is absent on bus'
                  self.Verdict = 'Passed'
                  self.Color = [black,black,green]
                  self.Result = [self.Current+':'+x,'absent','absent']
                  self.Verdict_counter = self.Verdict_counter+0
                  
              ```
          - `MainLibrary.Exec` **Exec1**
            - python:
              ```python
              r = self.Result
              
              self.Result_List.append(r)
              
              c = self.Color
              
              self.Color_List.append(c)
              ```
        - `MainLibrary.Exec` **Exec**
          - python:
            ```python
            print self.Result_List
            print self.Color_List
            print self.Verdict_counter
            ```
        - `Report.AddTable` **AddTable**
        - `MainLibrary.IfThenElse` **IfThenElse1**
          - condition: `self.Verdict_counter == 0`
          - condition: `self.Verdict_counter == 0`
          - condition: `self.Verdict_counter == 0`
          - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
            - attr: State=PrototypeInstance
            - param `Attributes` (in=True out=False) = `{}`
          - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
            - attr: State=PrototypeInstance
            - param `Attributes` (in=True out=False) = `{}`
    - `Report.CreateSubreport` **BUS_LOG**
      - `Report.AddTable` **AddTable**
      - `Report.AddText` **AddText**
    - `MainLibrary.Serial` **_Flush_all_data**
      - `MainLibrary.Exec` **Exec**
        - python:
          ```python
          import os
          
          print 'deleting the file:'+self.LIN_log_Path
          os.remove(self.LIN_log_Path)
          ```
