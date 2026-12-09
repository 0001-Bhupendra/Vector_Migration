# Cyclic_Message_Test

Source: `73489A64-D447-4550-A47A-9E0FF18F00DC.tbx`

- `MainLibrary.Serial` **Cyclic_Message_Test**
  - param `Arbitration_ID` (in=True out=True) = `0`
  - param `Cycle_Time` (in=True out=True) = `0.0`
  - param `Tolerance` (in=True out=True) = `0.0`
  - param `DLC` (in=True out=True) = `0`
  - `MainLibrary.Serial` **LP_7Z_Validation**
    - `MainLibrary.Serial` **Serial**
      - param `Cyc_time` (in=True out=True) = `0.0`
      - param `Avg_cycle_time` (in=True out=True) = `0.0`
      - param `dlc` (in=True out=True) = `0`
      - param `Arb_ID` (in=True out=True) = `0`
      - param `Output` (in=True out=True) = `[]`
      - param `Color` (in=True out=True) = `[]`
      - param `Cycle_time_in_seconds` (in=True out=True) = `0.0`
      - `MainLibrary.Exec` **Exec**
        - python:
          ```python
          if self.CAN_Channel=="BH CAN":
              CAN_Ch = "CAN"
          elif self.CAN_Channel=="C1 CAN":
              CAN_Ch = "C1_CAN"
          else:
              CAN_Ch = "C2_CAN"
              
          self.Cycle_time_in_seconds = self.Cycle_Time / 1000
          #print self.Cycle_Time
              
          self.Avg_cycle_time=0
              
          self.Var_Path = "()://BusSystems/CAN/"+CAN_Ch+"/"+self.Message_Name+"/RX/"
          self.Cyc_time_path = self.Var_Path + self.Message_Name + "_dt"
          self.DLC_Path = self.Var_Path + self.Message_Name + "_Length"
          self.Arb_ID_Path = self.Var_Path + self.Message_Name + "_ID" 
          ```
      - `Standard.LibraryLinkBlock` **Read** -> `XIL API Convenience.Read`
        - param `Value` (in=0 out=1) = `None`
        - param `OfflineValue` (in=True out=False) = `None`
      - `Standard.LibraryLinkBlock` **Read1** -> `XIL API Convenience.Read`
        - param `Value` (in=0 out=1) = `None`
        - param `OfflineValue` (in=True out=False) = `None`
      - `MainLibrary.For` **For**
        - `Standard.LibraryLinkBlock` **Read** -> `XIL API Convenience.Read`
          - param `Value` (in=0 out=1) = `None`
          - param `OfflineValue` (in=True out=False) = `None`
        - `MainLibrary.Exec` **Exec**
          - python:
            ```python
            self.Avg_cycle_time+=self.Cyc_time
            ```
        - `MainLibrary.Sleep` **Sleep**
      - `MainLibrary.Exec` **Exec1**
        - python:
          ```python
          #print self.Avg_cycle_time
          #print self.dlc
          #print self.Arb_ID
          self.Text = "Checking " + self.Message_Name + " Message on " + self.CAN_Channel
          
          if self.DLC==self.dlc:
              result1 = 1
              temp1=["Data Length Code (DLC)",self.DLC,self.dlc,"Passed"]
              temp2 = ["black","black","black","green"]
              #print "dlc check passed"
          else:
              result1 = 0
              temp1=["Data Length Code (DLC)",self.DLC,self.dlc,"Failed"]
              temp2 = ["black","black","black","red"]
              #print "dlc check failed"
              
          if self.Arbitration_ID==self.Arb_ID:
              result2 = 1
              temp3=["Arbitration ID (in decimal)",self.Arbitration_ID,self.Arb_ID,"Passed"]
              temp4 = ["black","black","black","green"]
              #print "ID check passed"
          else:
              result2 = 0
              temp3=["Arbitration ID (in decimal)",self.Arbitration_ID,self.Arb_ID,"Failed"]
              temp4 = ["black","black","black","red"]
              #print "ID check failed"
              
          self.Cyc_time = round((self.Avg_cycle_time / 100)*1000,3)
          #print self.Cyc_time
          
          #Calculate Tolerance
          max_limit = self.Cycle_Time + self.Tolerance
          min_limit = self.Cycle_Time - self.Tolerance
          #print max_limit
          #print min_limit
          
          if self.Cyc_time >= min_limit and self.Cyc_time <= max_limit:
              result3 = 1
              temp5=["Cycle Time (in ms)",self.Cycle_Time,self.Cyc_time,"Passed"]
              temp6 = ["black","black","black","green"]
              #print "pass"
          else:
              result3 = 0
              temp5=["Cycle Time (in ms)",self.Cycle_Time,self.Cyc_time,"Failed"]
              temp6 = ["black","black","black","red"]
              #print "fail"
          
          temp8=["black","black","black","black"]
          temp10=["black","black"]
          temp9=["Message Name", self.Message_Name]
          temp11=["CAN Channel", self.CAN_Channel]
          
          self.Output = [temp9,temp11,temp1,temp3,temp5]
          self.Color = [temp8,temp8,temp10,temp2,temp4,temp6]
          
          if result1==1 and result2==1 and result3==1:
              self.Verdict="Passed"
          else:
              self.Verdict = "Failed"
          ```
      - `Report.AddText` **AddText**
      - `Report.AddTable` **AddTable**
      - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
        - attr: State=PrototypeInstance
        - param `Attributes` (in=True out=False) = `{u'NameInReport': u'Check CAN Message Properties'}`
