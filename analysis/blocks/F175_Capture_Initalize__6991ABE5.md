# F175_Capture_Initalize

Source: `6991ABE5-9AA6-4120-BD21-E1F8A161758C.tbx`

- `MainLibrary.Serial` **F175_Capture_Initalize**
  - condition: `self.XCP_Signals == []`
  - param `VariablesToCapture` (in=True out=True) = `[]`
  - `MainLibrary.Serial` **_impl_**
    - condition: `self.XCP_Signals == []`
    - `MainLibrary.Serial` **Serial**
      - condition: `self.XCP_Signals == []`
      - param `RT_Signals` (in=True out=True) = `[u'si_sys_C1CAN_BRAKE_FE3_Enable', u'si_sys_TcSen_bTerm15_1', u'si_sys_TcSen_bTerm15_2', u'si_sys_NFR_NFR_Speed_FA', u'si_sys_NFR_NFR_Speed_FA_FailSts', u'si_sys_TcSen_bTermS']`
      - param `XCP_Signals` (in=True out=True) = `[u'sys_Tc_fahrzeuggeschwindigkeit_E2E', u'sys_Tc_bKlemme15', u'sys_Tc_DeKeySwitchSts']`
      - param `Raster_XCP` (in=True out=True) = `2ms time synchronous`
      - `MainLibrary.Serial` **Serial**
        - `MainLibrary.Exec` **Exec**
          - python:
            ```python
            
            list = self.VariablesToCapture
            RT_lst = []
            XCP_lst = []
            for x in list:
                #print x
                if ((x.startswith('si_')) or (x.startswith('so_'))):
                    RT_lst.append(x)
                    #print RT_lst
                else:
                    XCP_lst.append(x)
                    #print XCP_lst
                    
            #print RT_lst
            #print XCP_lst
            
            self.RT_Signals = RT_lst
            self.XCP_Signals = XCP_lst
                    
            ```
      - `MainLibrary.Serial` **_impl**
        - param `Signals` (in=True out=True) = `[u'si_sys_stTerm_Body', u'si_sys_kmphVehSpd', u'si_sys_reqFlashRi', u'si_sys_reqFlashLe', u'so_sys_ExtrLi_actvFlashLeDshb', u'so_sys_ExtrLi_actvFlashRiDshb', u'sys_ExtrLi_pwmFlashRiOn_Indicator_side_right', u'sys_ExtrLi_pwmFlashRiOn_Indicator_front_right', u'si_sys_stTerm_Chassis_1', u'sys_ExtrLi_pw...`
        - `MainLibrary.Exec` **Exec1**
          - python:
            ```python
            self.Signals = []
            
            ```
        - `MainLibrary.Range` **Range**
          - `MainLibrary.Exec` **Exec1**
            - python:
              ```python
              import re
              matching = []
              key = self.Current
              if any(key in s for s in _AD_.Mapping.LabelMapping):
                  matching = [s for s in _AD_.Mapping.LabelMapping if key in s]
                  self.Signals.extend(matching)
              else:
                  print str(self.Current) + '--->was not found in Map'
              ```
        - `MainLibrary.Exec` **Exec**
          - python:
            ```python
            self.Variables = []
            self.Variables = self.Signals
            ```
        - `Standard.LibraryLinkBlock` **InitializeCapture** -> `XIL API Convenience.InitializeCapture`
          - param `VariablePool` (in=True out=False) = `None`
          - param `Variables` (in=True out=False) = `[u'di_lds_0', u'di_lds_abl', u'ao_abl_l_k', u'so_BCM_01__BCM1_LDS_Stellung_KCAN', u'so_Licht_vorne_01__LV_Aussenlicht_def_KCAN', u'so_Licht_Anf_01__BCM1_Standlicht_Anf_KCAN', u'so_Licht_Anf_01__BCM1_Abblendlicht_Anf_KCAN', u'ao_abl_r_m']`
          - param `Downsampling` (in=True out=False) = `10`
          - param `DefaultDuration` (in=True out=False) = `500`
        - `MainLibrary.Exec` **Exec2** **[DISABLED]**
          - python:
            ```python
            print "Capture Initialization....."
            #x= "Capture Duration : " + str(self.Capture_Duration)
            #print x
            y = "VariablesToCapture : " + str(self.Signals)
            print y
            print "Cature Initialization Completed"
            ```
        - `Standard.LibraryLinkBlock` **ConfigureStartCondition** -> `XIL API Convenience.ConfigureStartCondition`
          - param `Defines` (in=True out=False) = `None`
          - param `Delay` (in=1 out=0) = `0.0`
          - param `TimeOut` (in=True out=False) = `10.0`
      - `MainLibrary.IfThenElse` **IfThenElse**
        - condition: `self.XCP_Signals == []`
        - condition: `self.XCP_Signals == []`
        - condition: `self.XCP_Signals == []`
        - `MainLibrary.Exec` **Exec**
          - python:
            ```python
            
                
            
            self.XCP_sys_a2l = []
            
            ```
        - `MainLibrary.Serial` **Serial1**
          - param `CCP_Signals` (in=True out=False) = `[]`
          - `MainLibrary.Exec` **Exec**
            - python:
              ```python
              self.CCP_Signals = []
              for x in self.XCP_Signals:
                  a = XCP_sys_a2l_map.get(str(x))
                  print a
                  self.CCP_Signals.append(a)
                  
              
              self.XCP_sys_a2l = []
              #self.XCP_sys_a2l = [self.XCP_Signals,self.CCP_Signals]
              i = 0
              for x in self.XCP_Signals:
                  print x
                  y = self.CCP_Signals[i]
                  self.XCP_sys_a2l.append([x,y])
                  i = i +1
              ```
          - `Standard.LibraryLinkBlock` **XCP Signals** -> `ControlDesk Access.AddSignalsToMainRecorder`
            - param `RemoveExistingSignalsFromMainRecorder` (in=1 out=0) = `True`
            - param `PlatformName` (in=1 out=0) = `XCP`
            - param `Raster` (in=1 out=0) = `2ms time synchronous`
            - param `Variables` (in=1 out=0) = `[u'MCore_bKl15_2_zas']`
