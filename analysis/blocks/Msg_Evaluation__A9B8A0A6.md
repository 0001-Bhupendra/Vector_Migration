# Msg_Evaluation

Source: `A9B8A0A6-3C83-4AF1-BBF7-C08104D0F1CD.tbx`

- `MainLibrary.Serial` **Msg_Evaluation**
  - condition: `self.Msg_present_on_CAN_BUS == []`
  - condition: `self.Verdict_counter == 0`
  - condition: `self.Msg_absent_on_CAN_BUS == []`
  - condition: `self.Verdict_counter == 0`
  - param `Msg_present_on_CAN_BUS` (in=True out=True) = `[]`
  - param `Msg_absent_on_CAN_BUS` (in=True out=True) = `[]`
  - `MainLibrary.Serial` **_impl**
    - condition: `self.Msg_present_on_CAN_BUS == []`
    - condition: `self.Verdict_counter == 0`
    - condition: `self.Msg_absent_on_CAN_BUS == []`
    - condition: `self.Verdict_counter == 0`
    - param `data` (in=True out=True) = `[['21981.1142586', '1', '1EB', 'Tx', 'd', '7', '00', '00', '00', '00', '00', '00', '00'], ['21981.1145147', '1', '1EC', 'Tx', 'd', '6', '00', '00', '00', '00', '00', '00'], ['21981.1148251', '1', '210', 'Tx', 'd', '8', '00', '00', '00', '00', '00', '00', '00', '00'], ['21981.1150713', '1', '212', 'T...`
    - param `File_log` (in=True out=True) = `date Mon Apr 8 15:51:17 2019 base hex  timestamps absolute no internal events logged // 21981.089781,15:51:17:799326,08-Apr-19,EVENT,MonitorStart,ds1006 // 21981.095777,15:51:17:805326,08-Apr-19,EVENT,SyncStart 21981.1139944 1 1EA Tx d 7 00 00 00 00 00 00 00 21981.1142586 1 1EB Tx d 7 00 00 00 00 00...`
    - param `Msg_present_on_CAN_BUS` (in=True out=True) = `[u'58B', u'suhas', u'chai']`
    - param `Msg_on_BUS` (in=True out=True) = `[]`
    - param `Msg_absent_on_CAN_BUS` (in=True out=True) = `[u'58B', u'suhas', u'chai']`
    - `MainLibrary.Exec` **_get_list_from_Logged_file**
      - python:
        ```python
        import numpy as np
        import matplotlib.pyplot as plt
        path = self.BUS_Log_Path
        #print path
        f = open(path)
        self.File_log = f.read()
        f.close()
        
        def Convert(string): 
            li = []
            li.append(string.split("\n")) 
            return li 
        
        #print li
        
        #data2 = []
        data3 = (Convert(self.File_log))
        #print self.File_log
        #print data3
        temp = data3[0] 
        #print temp
        data2 = temp[6:-4]
        
        #print data2
        self.data = []
        self.Msg_on_BUS = []
        
        
        for row in data2:
            temp2 = []
            temp2.append(row.split(" "))
            self.data.append(temp2)
                
        #print self.data
        
        for row in self.data:
            msg_data = []
            msg_data = row[0]
            #print msg_data
            if msg_data[3]=='Rx':
                self.Msg_on_BUS.append(msg_data[2])
        
        #print self.Msg_on_BUS
        ```
    - `MainLibrary.Serial` **_evaluate_msg_present**
      - condition: `self.Msg_present_on_CAN_BUS == []`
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
        - condition: `self.Msg_present_on_CAN_BUS == []`
        - condition: `self.Msg_present_on_CAN_BUS == []`
        - condition: `self.Msg_present_on_CAN_BUS == []`
        - condition: `self.Verdict_counter == 0`
        - condition: `self.Verdict_counter == 0`
        - `Operation` **Operation**
        - `MainLibrary.Range` **Range**
          - param `Verdict` (in=True out=True) = `Passed`
          - param `Msg` (in=True out=True) = `36 present on bus`
          - param `Result` (in=True out=True) = `[u'NM_MASTER_REQ_BCM', 'present', 'present']`
          - param `Color` (in=True out=True) = `[(0, 0, 0), (0, 0, 0), (0, 128, 0)]`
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
      - condition: `self.Msg_absent_on_CAN_BUS == []`
      - condition: `self.Verdict_counter == 0`
      - param `Result_List` (in=True out=True) = `[['NM_MASTER_REQ_BCM:36', 'absent', 'absent'], ['VCU_SUMMON_1:521', 'absent', 'absent'], ['BCM_SYSTEM_STATE_TPMS:451', 'absent', 'absent'], ['VCU_INFO_5:512', 'absent', 'present'], ['VCU_INFO_2:471', 'absent', 'present'], ['VCU_INFO_3:472', 'absent', 'present'], ['BCM_WARNING_TPMS:456', 'absent', 'a...`
      - param `Color_List` (in=True out=True) = `[[(0, 0, 0), (0, 0, 0), (0, 0, 0)], [(0, 0, 0), (0, 0, 0), (0, 128, 0)], [(0, 0, 0), (0, 0, 0), (0, 128, 0)], [(0, 0, 0), (0, 0, 0), (0, 128, 0)], [(0, 0, 0), (0, 0, 0), (255, 0, 0)], [(0, 0, 0), (0, 0, 0), (255, 0, 0)], [(0, 0, 0), (0, 0, 0), (255, 0, 0)], [(0, 0, 0), (0, 0, 0), (0, 128, 0)], [(0, ...`
      - param `Verdict_counter` (in=True out=True) = `9`
      - `MainLibrary.Exec` **Exec**
        - python:
          ```python
          self.Color_List=[[black,black,black]]
          self.Result_List=[]
          self.Verdict_counter = 0
          ```
      - `MainLibrary.IfThenElse` **IfThenElse**
        - condition: `self.Msg_absent_on_CAN_BUS == []`
        - condition: `self.Msg_absent_on_CAN_BUS == []`
        - condition: `self.Msg_absent_on_CAN_BUS == []`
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
        - `MainLibrary.Exec` **Exec** **[DISABLED]**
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
      - `Report.AddTable` **AddTable** **[DISABLED]**
      - `Report.AddText` **AddText**
    - `MainLibrary.Serial` **_Flush_all_data**
      - `MainLibrary.Exec` **Exec**
        - python:
          ```python
          import os
          
          print 'deleting the file:'+self.BUS_Log_Path
          os.remove(self.BUS_Log_Path)
          ```
