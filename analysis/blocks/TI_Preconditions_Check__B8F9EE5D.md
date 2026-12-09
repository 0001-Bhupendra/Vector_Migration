# TI_Preconditions_Check

Source: `B8F9EE5D-421D-4A8E-904B-39C1797D3540.tbx`

- `MainLibrary.Serial` **TI_Preconditions_Check**
  - `MainLibrary.Serial` **Turn Indicators Preconditions Check**
    - `MainLibrary.Serial` **Left Lane Change**
      - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
        - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_NVO/TX/LChangeLaneSts`
        - param `Value` (in=True out=False) = `1`
      - `MainLibrary.Sleep` **Sleep1**
      - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
        - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C2_CAN/STATUS_C_LCU/TX/Left_TI_Feedback`
        - param `Value` (in=True out=False) = `1`
      - `MainLibrary.Sleep` **Sleep**
      - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
        - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_NVO/TX/LChangeLaneSts`
        - param `Value` (in=True out=False) = `0`
      - `MainLibrary.Sleep` **Sleep2**
      - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
        - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C2_CAN/STATUS_C_LCU/TX/Left_TI_Feedback`
        - param `Value` (in=True out=False) = `0`
    - `MainLibrary.Serial` **Right Lane Change**
      - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
        - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_NVO/TX/RChangeLaneSts`
        - param `Value` (in=True out=False) = `1`
      - `MainLibrary.Sleep` **Sleep1**
      - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
        - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C2_CAN/STATUS_C_LCU/TX/Right_TI_Feedback`
        - param `Value` (in=True out=False) = `1`
      - `MainLibrary.Sleep` **Sleep**
      - `Standard.LibraryLinkBlock` **Write3** -> `XIL API Convenience.Write`
        - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/STATUS_NVO/TX/RChangeLaneSts`
        - param `Value` (in=True out=False) = `0`
      - `MainLibrary.Sleep` **Sleep2**
      - `Standard.LibraryLinkBlock` **Write4** -> `XIL API Convenience.Write`
        - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C2_CAN/STATUS_C_LCU/TX/Right_TI_Feedback`
        - param `Value` (in=True out=False) = `0`
    - `MainLibrary.Serial` **Hazard**
      - `MainLibrary.Serial` **Hazard Activation**
        - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
          - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Blinker_Warnblinker/C42_hazard_lights_on_request_button/Control/Value`
          - param `Value` (in=True out=False) = `0`
        - `Standard.LibraryLinkBlock` **Write5** -> `XIL API Convenience.Write`
          - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Blinker_Warnblinker/C42_hazard_lights_on_request_button/Control/Value`
          - param `Value` (in=True out=False) = `1`
        - `MainLibrary.Sleep` **Sleep1**
        - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
          - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C2_CAN/STATUS_C_LCU/TX/Left_TI_Feedback`
          - param `Value` (in=True out=False) = `1`
        - `Standard.LibraryLinkBlock` **Write6** -> `XIL API Convenience.Write`
          - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C2_CAN/STATUS_C_LCU/TX/Right_TI_Feedback`
          - param `Value` (in=True out=False) = `1`
        - `Standard.LibraryLinkBlock` **Write7** -> `XIL API Convenience.Write`
          - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Blinker_Warnblinker/C42_hazard_lights_on_request_button/Control/Value`
          - param `Value` (in=True out=False) = `0`
      - `MainLibrary.Sleep` **Sleep1**
      - `MainLibrary.Serial` **Hazard Deactivation**
        - `Standard.LibraryLinkBlock` **Write1** -> `XIL API Convenience.Write`
          - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Blinker_Warnblinker/C42_hazard_lights_on_request_button/Control/Value`
          - param `Value` (in=True out=False) = `0`
        - `Standard.LibraryLinkBlock` **Write5** -> `XIL API Convenience.Write`
          - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Blinker_Warnblinker/C42_hazard_lights_on_request_button/Control/Value`
          - param `Value` (in=True out=False) = `1`
        - `MainLibrary.Sleep` **Sleep1**
        - `Standard.LibraryLinkBlock` **Write2** -> `XIL API Convenience.Write`
          - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C2_CAN/STATUS_C_LCU/TX/Left_TI_Feedback`
          - param `Value` (in=True out=False) = `0`
        - `Standard.LibraryLinkBlock` **Write6** -> `XIL API Convenience.Write`
          - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C2_CAN/STATUS_C_LCU/TX/Right_TI_Feedback`
          - param `Value` (in=True out=False) = `0`
        - `Standard.LibraryLinkBlock` **Write7** -> `XIL API Convenience.Write`
          - param `Variable` (in=True out=False) = `()://Model Root/IOUserInterface/BCM/Blinker_Warnblinker/C42_hazard_lights_on_request_button/Control/Value`
          - param `Value` (in=True out=False) = `0`
    - `MainLibrary.Serial` **Checking FailSts Signals**
      - param `LHF_FailSts` (in=True out=True) = `0`
      - param `RHF_FailSts` (in=True out=True) = `0`
      - param `LHR_FailSts` (in=True out=True) = `0`
      - param `RHR_FailSts` (in=True out=True) = `0`
      - param `Output` (in=True out=True) = `[]`
      - param `Color` (in=True out=True) = `[]`
      - `Standard.LibraryLinkBlock` **Read** -> `XIL API Convenience.Read`
        - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/EXTERNAL_LIGHTS/RX/LHFTurnLightFailSts`
        - param `Value` (in=0 out=1) = `3L`
        - param `OfflineValue` (in=True out=False) = `None`
      - `Standard.LibraryLinkBlock` **Read1** -> `XIL API Convenience.Read`
        - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/EXTERNAL_LIGHTS/RX/RHFTurnLightFailSts`
        - param `Value` (in=0 out=1) = `3L`
        - param `OfflineValue` (in=True out=False) = `None`
      - `Standard.LibraryLinkBlock` **Read2** -> `XIL API Convenience.Read`
        - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/EXTERNAL_LIGHTS/RX/LHRTurnLightFailSts`
        - param `Value` (in=0 out=1) = `3L`
        - param `OfflineValue` (in=True out=False) = `None`
      - `Standard.LibraryLinkBlock` **Read3** -> `XIL API Convenience.Read`
        - param `Variable` (in=True out=False) = `()://BusSystems/CAN/CAN/EXTERNAL_LIGHTS/RX/RHRTurnLightFailSts`
        - param `Value` (in=0 out=1) = `3L`
        - param `OfflineValue` (in=True out=False) = `None`
      - `MainLibrary.Exec` **Exec**
        - python:
          ```python
          temp1=[]
          temp2=[]
          temp3=[]
          temp4=[]
          temp5=[]
          temp6=[]
          temp7=[]
          temp8=[]
          
          if self.LHF_FailSts == 0:
              temp1 = ["sys_F051_LHFTurnLightFailSts","0","0","Passed"]
              temp5 = ["black","blue","blue","green"]
          
          else:
              temp1 = ["sys_F051_LHFTurnLightFailSts","0","1","Failed"]
              temp5 = ["black","blue","blue","red"]
              
          if self.LHR_FailSts == 0:
              temp2 = ["sys_F051_LHRTurnLightFailSts","0","0","Passed"]
              temp6 = ["black","blue","blue","green"]
          
          else:
              temp2 = ["sys_F051_LHRTurnLightFailSts","0","1","Failed"]
              temp6 = ["black","blue","blue","red"]
              
          if self.RHF_FailSts == 0:
              temp3 = ["sys_F051_RHFTurnLightFailSts","0","0","Passed"]
              temp7 = ["black","blue","blue","green"]
          
          else:
              temp3 = ["sys_F051_RHFTurnLightFailSts","0","1","Failed"]
              temp7 = ["black","blue","blue","red"]
              
          if self.RHR_FailSts == 0:
              temp4 = ["sys_F051_RHRTurnLightFailSts","0","0","Passed"]
              temp8 = ["black","blue","blue","green"]
          
          else:
              temp4 = ["sys_F051_RHRTurnLightFailSts","0","1","Failed"]
              temp8 = ["black","blue","blue","red"]
              
          self.Output=[temp1,temp2,temp3,temp4]
          self.Color=[["black","black","black","black"],temp5,temp6,temp7,temp8]
          
          if self.LHF_FailSts == 0 and self.LHR_FailSts==0 and self.RHF_FailSts==0 and self.RHR_FailSts==0:
              self.Verdict = "Passed"
          else:
              self.Verdict = "Failed"
          ```
      - `Report.AddTable` **AddTable**
      - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
        - attr: State=PrototypeInstance
        - param `Attributes` (in=True out=False) = `{}`
