# XCP_Param_Impulse_Value_and_Duration_Measurement

Source: `16EB924F-D0EC-4C90-A088-87CA28FC0BDD.tbx`

- `MainLibrary.Serial` **XCP_Param_Impulse_Value_and_Duration_Measurement**
  - condition: `(_AD_.ReportType != 'kein Plot') `
  - condition: `(_AD_.ReportType != 'kein Plot') `
  - condition: `(_AD_.FlankenVorhanden == 'ja') `
  - condition: `(_AD_.BerechnungMoeglich == 1) `
  - param `Min_Value` (in=True out=True) = `0.0`
  - param `Max_Value` (in=True out=True) = `0.0`
  - param `Tolerance` (in=True out=True) = `0.0`
  - param `Interval_Start` (in=True out=True) = `0`
  - param `Interval_Stop` (in=True out=True) = `0`
  - `MainLibrary.Serial` **Serial**
    - condition: `(_AD_.ReportType != 'kein Plot') `
    - condition: `(_AD_.ReportType != 'kein Plot') `
    - condition: `(_AD_.FlankenVorhanden == 'ja') `
    - condition: `(_AD_.BerechnungMoeglich == 1) `
    - param `Pulse_Duration` (in=True out=True) = `0.0`
    - `MainLibrary.ExecFile` **Parameters**
      - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_Parameters.py`
    - `MainLibrary.Exec` **Exec1**
      - python:
        ```python
        #print self.Pulsdaurer_Soll
        y = self.Pulsdaurer_Soll
        #print y
        config = Parameter_Value[y]
        #print config
        
        self.Pulse_Duration = float(config)
        ```
    - `MainLibrary.Serial` **XCP_Impulse_Value_and_Duration_Measurement**
      - condition: `(_AD_.ReportType != 'kein Plot') `
      - condition: `(_AD_.ReportType != 'kein Plot') `
      - condition: `(_AD_.FlankenVorhanden == 'ja') `
      - condition: `(_AD_.BerechnungMoeglich == 1) `
      - param `Pulsdaurer_Soll` (in=True out=True) = `0.0`
      - param `Min_Value` (in=True out=True) = `0.0`
      - param `Max_Value` (in=True out=True) = `0.0`
      - param `Tolearance` (in=True out=True) = `0.0`
      - param `Interval_Start` (in=True out=True) = `0`
      - param `Interval_Stop` (in=True out=True) = `0`
      - `MainLibrary.Serial` **Serial**
        - condition: `(_AD_.ReportType != 'kein Plot') `
        - condition: `(_AD_.ReportType != 'kein Plot') `
        - condition: `(_AD_.FlankenVorhanden == 'ja') `
        - condition: `(_AD_.BerechnungMoeglich == 1) `
        - param `Signal_a2l` (in=True out=True) = `MCore_DeVPSDoorLockCntrl`
        - `MainLibrary.Exec` **Exec**
          - python:
            ```python
            self.Signal_a2l = XCP_sys_a2l_map.get(str(self.Signal))
            ```
        - `MainLibrary.Serial` **Impulse_Value_and_Duration_Measurement**
          - condition: `(_AD_.ReportType != 'kein Plot') `
          - condition: `(_AD_.ReportType != 'kein Plot') `
          - condition: `(_AD_.FlankenVorhanden == 'ja') `
          - condition: `(_AD_.BerechnungMoeglich == 1) `
          - param `Signal` (in=True out=True) = `HiL_In_DWA_Horn`
          - param `Pulsdauer_Soll` (in=True out=True) = `50`
          - param `Toleranz` (in=True out=True) = `0.1`
          - param `Intervall_Start` (in=True out=True) = `0`
          - param `Intervall_Stop` (in=True out=True) = `0`
          - param `ReportType` (in=True out=True) = `Plot einfügen`
          - param `Schwellwert` (in=True out=True) = `0`
          - param `Min_Value` (in=True out=True) = `0.0`
          - param `Min_Value_Tolerance` (in=True out=True) = `0.0`
          - param `Max_Value` (in=True out=True) = `0.0`
          - param `Max_Value_Tolerance` (in=True out=True) = `0.0`
          - `MainLibrary.Serial` **Serial**
            - condition: `(_AD_.ReportType != 'kein Plot') `
            - condition: `(_AD_.ReportType != 'kein Plot') `
            - condition: `(_AD_.FlankenVorhanden == 'ja') `
            - condition: `(_AD_.BerechnungMoeglich == 1) `
            - param `Signals` (in=True out=True) = `[]`
            - `MainLibrary.Serial` **Serial**
              - condition: `(_AD_.ReportType != 'kein Plot') `
              - condition: `(_AD_.ReportType != 'kein Plot') `
              - condition: `(_AD_.FlankenVorhanden == 'ja') `
              - condition: `(_AD_.BerechnungMoeglich == 1) `
              - `MainLibrary.Serial` **_impl**
                - condition: `(_AD_.ReportType != 'kein Plot') `
                - condition: `(_AD_.ReportType != 'kein Plot') `
                - condition: `(_AD_.FlankenVorhanden == 'ja') `
                - condition: `(_AD_.BerechnungMoeglich == 1) `
                - param `BerechnungMoeglich` (in=True out=True) = `1`
                - param `Signalart` (in=True out=True) = `int`
                - param `FlankenVorhanden` (in=True out=True) = `ja`
                - param `Min_Value_Actual` (in=True out=True) = `0.0`
                - param `Max_Value_Actual` (in=True out=True) = `1.0`
                - param `Result_Dict_XCP` (in=True out=True) = `{}`
                - param `CaptureResultAll` (in=False out=True) = `{u'XCP_XCP_Event10ms': {u'p_Horn_enaHornWoTerm15': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,...`
                - `MainLibrary.Serial` **Print Start**
                  - param `Text` (in=True out=True) = `Auswertung Impulsdauer fÃ¼r Signal:  MCore_DeVPSDoorLockCntrl`
                  - `MainLibrary.Exec` **editText**
                    - python:
                      ```python
                      print '----------------------------------------------------------------------'
                      self.Text = '- %s | delta: %.3f Auswertung Impulsdauer für Signal:  %s gestartet!' % (time.strftime('%X'),(time.time()-SequenceStartTime),self.Signal)
                      print self.Text
                      self.Text = 'Auswertung Impulsdauer für Signal:  %s' % self.Signal
                      self.Signal_Werte = [[],[]]
                      
                      ```
                  - `Report.AddText` **AddText**
                  - `Standard.LibraryLinkBlock` **XCP_Funktion_calcSignalintervall** -> `BCM Common Library.XCP_Funktion_calcSignalintervall`
                    - param `calcStartIntervall` (in=True out=True) = `0`
                    - param `calcStoppIntervall` (in=True out=True) = `0`
                - `MainLibrary.Serial` **Function_calc_Signalintervall** **[DISABLED]**
                  - param `calcStartIntervall` (in=True out=True) = `0`
                  - param `calcStoppIntervall` (in=True out=True) = `0`
                  - `MainLibrary.Serial` **_impl**
                    - `MainLibrary.Serial` **GetSignalFrom_Dictionary_Captured_Result**
                      - param `Dictionary` (in=True out=True) = `{}`
                      - `MainLibrary.Exec` **Exec**
                        - python:
                          ```python
                          
                          #print self.calcSignalName
                          self.calcSignalWerte = self.Result_Dict_XCP[self.calcSignalName]
                          ```
                    - `MainLibrary.Exec` **calcIntervall**
                      - python:
                        ```python
                        if  self.calcStartIntervall != self.calcStoppIntervall      and \
                            self.calcStartIntervall < self.calcStoppIntervall       and \
                            self.calcStartIntervall >= 0                            and \
                            self.calcStoppIntervall <= len(self.calcSignalWerte[0])   :
                            print 'Intervall für Signal %s wird auf %d Werte beschnitten.' % (self.calcSignalName, self.calcStoppIntervall-self.calcStartIntervall)
                            self.calcSignalWerte = [self.calcSignalWerte[0][self.calcStartIntervall:self.calcStoppIntervall],self.calcSignalWerte[1][self.calcStartIntervall:self.calcStoppIntervall]]
                        elif self.calcStartIntervall > self.calcStoppIntervall:
                            print 'Intervall für Signal %s wird auf %d Werte beschnitten.' % (self.calcSignalName, len(self.calcSignalWerte[0])-self.calcStartIntervall)
                            self.calcSignalWerte = [self.calcSignalWerte[0][self.calcStartIntervall:],self.calcSignalWerte[1][self.calcStartIntervall:]]
                        else:
                            print 'Intervall für Signal %s wird nicht beschnitten. Es werden %d Werte zur Verfügung gestellt' % (self.calcSignalName, len(self.calcSignalWerte[0]))
                        
                        ```
                - `MainLibrary.IfThenElse` **Plot in Report einfuegen1**
                  - condition: `(_AD_.ReportType != 'kein Plot') `
                  - condition: `(_AD_.ReportType != 'kein Plot') `
                  - condition: `(_AD_.ReportType != 'kein Plot') `
                  - `Evaluation.AddSignalToReport` **AddSignalToReport**
                  - `MainLibrary.Exec` **print**
                    - python:
                      ```python
                      print 'Plot wurde zu Report hinzugefügt.'
                      ```
                  - `Operation` **Operation**
                - `Evaluation.GetCharacteristic` **Get Min Value**
                - `Evaluation.GetCharacteristic` **Get Max Value**
                - `MainLibrary.IfThenElse` **Plot in Report einfuegen** **[DISABLED]**
                  - condition: `(_AD_.ReportType != 'kein Plot') `
                  - condition: `(_AD_.ReportType != 'kein Plot') `
                  - condition: `(_AD_.ReportType != 'kein Plot') `
                  - `Standard.LibraryLinkBlock` **Add_Graph_to_Report** -> `BCM Common Library.Add_Graph_to_Report`
                  - `MainLibrary.Exec` **print**
                    - python:
                      ```python
                      print 'Plot wurde zu Report hinzugefügt.'
                      ```
                  - `Operation` **Operation**
                - `Standard.LibraryLinkBlock` **Function_calcSignalart** -> `BCM Common Library.Function_calcSignalart`
                  - param `Signalart` (in=True out=True) = `bool`
                - `Standard.LibraryLinkBlock` **Function_calcSignalBinarisieren** -> `BCM Common Library.Function_calcSignalBinarisieren`
                  - param `Schwellwert` (in=True out=True) = `0.0`
                - `Standard.LibraryLinkBlock` **Function_calcFlankenVorhanden** -> `BCM Common Library.Function_calcFlankenVorhanden`
                  - param `Schwellwert` (in=True out=True) = `0.5`
                  - param `FlankenVorhanden` (in=True out=True) = `ja`
                - `MainLibrary.IfThenElse` **Flanken bestimmen**
                  - condition: `(_AD_.FlankenVorhanden == 'ja') `
                  - condition: `(_AD_.BerechnungMoeglich == 1) `
                  - condition: `(_AD_.FlankenVorhanden == 'ja') `
                  - condition: `(_AD_.FlankenVorhanden == 'ja') `
                  - condition: `(_AD_.BerechnungMoeglich == 1) `
                  - `MainLibrary.Serial` **_impl**
                    - condition: `(_AD_.BerechnungMoeglich == 1) `
                    - param `ZeitenPositiveFlanken` (in=True out=True) = `[]`
                    - param `ZeitenNegativeFlanken` (in=True out=True) = `[]`
                    - param `AnzahlPositiveFlanken` (in=True out=True) = `5`
                    - param `AnzahlNegativeFlanken` (in=True out=True) = `5`
                    - `Standard.LibraryLinkBlock` **Function_calcAnzahlPositionFlanken** -> `BCM Common Library.Function_calcAnzahlPositionFlanken`
                      - param `Schwellwert` (in=True out=True) = `0.5`
                      - param `ZeitenNegativeFlanken` (in=True out=True) = `[3.715, 4.515, 5.316, 6.115, 6.915, 7.716, 8.515, 9.316, 10.115, 10.915, 11.716, 12.516, 13.316, 14.116, 14.916, 15.716, 16.516, 17.316, 18.116, 18.916, 19.716, 20.516, 21.315, 22.115, 22.915, 23.716, 24.515, 25.316, 26.115, 26.915, 27.715, 28.315]`
                      - param `AnzahlPositiveFlanken` (in=True out=True) = `32`
                      - param `AnzahlNegativeFlanken` (in=True out=True) = `32`
                      - param `ZeitenPositiveFlanken` (in=True out=True) = `[3.303, 4.103, 4.903, 5.703, 6.503, 7.303, 8.103, 8.903, 9.703, 10.503, 11.303, 12.103, 12.903, 13.703, 14.503, 15.303, 16.103, 16.903, 17.703, 18.503, 19.303, 20.103, 20.903, 21.703, 22.503, 23.303, 24.103, 24.903, 25.703, 26.503, 27.303, 28.103]`
                    - `MainLibrary.Exec` **calcFrequenzberechnung moeglich**
                      - python:
                        ```python
                        if self.AnzahlPositiveFlanken != 0 and self.AnzahlNegativeFlanken != 0:
                            self.BerechnungMoeglich = 1
                        else:
                            self.BerechnungMoeglich = 0
                        ```
                    - `MainLibrary.IfThenElse` **Berechnung moeglich**
                      - condition: `(_AD_.BerechnungMoeglich == 1) `
                      - condition: `(_AD_.BerechnungMoeglich == 1) `
                      - condition: `(_AD_.BerechnungMoeglich == 1) `
                      - `MainLibrary.Serial` **_impl**
                        - param `Periodenlaenge` (in=True out=True) = `1.0024999999113788`
                        - param `Ergebnis` (in=True out=True) = `0`
                        - param `Toleranz` (in=True out=True) = `0.5`
                        - param `Pulsdauer` (in=True out=True) = `0.5099999996455153`
                        - param `Verdict_1` (in=True out=True) = `Failed`
                        - param `Verdict_Count` (in=True out=True) = `4`
                        - `MainLibrary.Exec` **ReportText1**
                          - python:
                            ```python
                            self.Verdict_Count=0
                            ```
                        - `MainLibrary.Serial` **calc and report gen for impulse duration**
                          - `Standard.LibraryLinkBlock` **Function_calcPeriodenlaenge** -> `BCM Common Library.Function_calcPeriodenlaenge`
                            - param `ZeitenPositiveFlanken` (in=True out=True) = `[]`
                            - param `ZeitenNegativeFlanken` (in=True out=True) = `[]`
                            - param `Periodenlaenge` (in=True out=True) = `0.9170731707317071`
                          - `MainLibrary.Exec` **calcImplusdauer**
                            - python:
                              ```python
                              pFlanken = self.ZeitenPositiveFlanken[:]
                              nFlanken = self.ZeitenNegativeFlanken[:]
                              
                              if pFlanken[0]<nFlanken[0]:
                                  ersteFlanke = 'positiv'
                              else:
                                  ersteFlanke = 'negativ'
                              
                              if ersteFlanke == 'positiv':
                                  self.Pulsdauer = nFlanken[0] - pFlanken[0]
                              else:
                                  self.Pulsdauer = pFlanken[0] - nFlanken[0]
                              
                              print "*********************************"
                              print self.Pulsdauer
                              print self.Pulsdauer_Soll
                              print self.Toleranz
                              print "*********************************"
                              
                              if  self.Pulsdauer >= self.Pulsdauer_Soll-self.Toleranz and self.Pulsdauer <= self.Pulsdauer_Soll+self.Toleranz:
                                  self.Ergebnis = 1 
                              else:
                                  self.Ergebnis = 0 
                              
                              print 'Impulsdauer: %.3f [Sekunden]' % self.Pulsdauer
                              
                              del pFlanken, nFlanken, ersteFlanke
                              ```
                          - `Standard.LibraryLinkBlock` **Function_set_clsResult** -> `BCM Common Library.Function_set_clsResult`
                            - param `cls_Result` (in=True out=True) = `0`
                          - `Standard.LibraryLinkBlock` **Function_clsResult_into_Dict** -> `BCM Common Library.Function_clsResult_into_Dict`
                            - param `Prefix` (in=True out=True) = `cls_`
                            - param `Postfix` (in=True out=True) = `_Impuls`
                          - `MainLibrary.Serial` **ReportGenerierung**
                            - param `Spalten` (in=True out=True) = `[]`
                            - param `Daten` (in=True out=True) = `[]`
                            - param `Farben` (in=True out=True) = `[]`
                            - `MainLibrary.Exec` **ReportText**
                              - python:
                                ```python
                                #Spalten
                                self.Spalten = ['Zeit [sec]', 'Signal', 'Soll min', 'Soll max', 'Impulsdauer [sec]']
                                if clsResult == 1:    
                                    self.Farben  = [[black, black, black, black, black]]
                                    print 'Result: Passed'
                                else:
                                    self.Farben  = [[black, black, black, black, red]]
                                    print 'Result: Failed'
                                    self.Verdict_Count = self.Verdict_Count+1
                                
                                #Daten
                                self.Daten = [['%.3f' % (time.time()-SequenceStartTime),self.Signal, self.Pulsdauer_Soll-self.Toleranz,self.Pulsdauer_Soll+self.Toleranz, self.Pulsdauer]]
                                
                                if clsResult == 1:    
                                    self.Farben.append([black, black, black, black, green])
                                    self.Verdict_1 = 'Passed'
                                else:
                                    self.Farben.append([black, black, black, black, red])
                                    self.Verdict_1 = 'Failed'
                                    self.Verdict_Count = self.Verdict_Count+1
                                ```
                            - `Report.AddTable` **AddTable**
                            - `MainLibrary.Exec` **del Listen**
                              - python:
                                ```python
                                self.Spalten = []
                                self.Farben = []
                                self.Daten = []
                                ```
                        - `MainLibrary.Serial` **report gen for min value**
                          - `MainLibrary.Exec` **calc min val**
                            - python:
                              ```python
                              self.Ergebnis = 0 
                              
                              if  self.Min_Value_Actual >= self.Min_Value-self.Min_Value_Tolerance and self.Min_Value_Actual <= self.Min_Value+self.Min_Value_Tolerance:
                                  self.Ergebnis = 1 
                              else:
                                  self.Ergebnis = 0 
                              
                              print 'Impulse min val: ', self.Min_Value_Actual
                              ```
                          - `Standard.LibraryLinkBlock` **Function_set_clsResult** -> `BCM Common Library.Function_set_clsResult`
                            - param `cls_Result` (in=True out=True) = `0`
                          - `Standard.LibraryLinkBlock` **Function_clsResult_into_Dict** -> `BCM Common Library.Function_clsResult_into_Dict`
                            - param `Prefix` (in=True out=True) = `cls_`
                            - param `Postfix` (in=True out=True) = `_min value`
                          - `MainLibrary.Serial` **ReportGenerierung**
                            - param `Spalten` (in=True out=True) = `[]`
                            - param `Daten` (in=True out=True) = `[]`
                            - param `Farben` (in=True out=True) = `[]`
                            - `MainLibrary.Exec` **ReportText**
                              - python:
                                ```python
                                #Spalten
                                self.Spalten = ['Zeit [sec]', 'Signal', 'Soll min', 'Soll max', 'Min Value']
                                if clsResult == 1:    
                                    self.Farben  = [[black, black, black, black, black]]
                                    print 'Result: Passed'
                                else:
                                    self.Farben  = [[black, black, black, black, red]]
                                    print 'Result: Failed'
                                    self.Verdict_Count = self.Verdict_Count+1
                                
                                #Daten
                                self.Daten = [['%.3f' % (time.time()-SequenceStartTime),self.Signal, self.Min_Value-self.Min_Value_Tolerance,self.Min_Value+self.Min_Value_Tolerance, self.Min_Value_Actual]]
                                
                                if clsResult == 1:    
                                    self.Farben.append([black, black, black, black, green])
                                else:
                                    self.Farben.append([black, black, black, black, red])
                                    self.Verdict_Count = self.Verdict_Count+1
                                ```
                            - `Report.AddTable` **AddTable**
                            - `MainLibrary.Exec` **del Listen**
                              - python:
                                ```python
                                self.Spalten = []
                                self.Farben = []
                                self.Daten = []
                                ```
                        - `MainLibrary.Serial` **report gen for max value**
                          - `MainLibrary.Exec` **calc max val**
                            - python:
                              ```python
                              self.Ergebnis = 0 
                              
                              if  self.Max_Value_Actual >= self.Max_Value-self.Max_Value_Tolerance and self.Max_Value_Actual <= self.Max_Value+self.Max_Value_Tolerance:
                                  self.Ergebnis = 1 
                              else:
                                  self.Ergebnis = 0 
                              
                              print 'Impulse max val: ', self.Max_Value_Actual
                              ```
                          - `Standard.LibraryLinkBlock` **Function_set_clsResult** -> `BCM Common Library.Function_set_clsResult`
                            - param `cls_Result` (in=True out=True) = `0`
                          - `Standard.LibraryLinkBlock` **Function_clsResult_into_Dict** -> `BCM Common Library.Function_clsResult_into_Dict`
                            - param `Prefix` (in=True out=True) = `cls_`
                            - param `Postfix` (in=True out=True) = `_min value`
                          - `MainLibrary.Serial` **ReportGenerierung**
                            - param `Spalten` (in=True out=True) = `[]`
                            - param `Daten` (in=True out=True) = `[]`
                            - param `Farben` (in=True out=True) = `[]`
                            - `MainLibrary.Exec` **ReportText**
                              - python:
                                ```python
                                #Spalten
                                self.Spalten = ['Zeit [sec]', 'Signal', 'Soll min', 'Soll max', 'Max Value']
                                if clsResult == 1:    
                                    self.Farben  = [[black, black, black, black, black]]
                                    print 'Result: Passed'
                                else:
                                    self.Farben  = [[black, black, black, black, red]]
                                    print 'Result: Failed'
                                    self.Verdict_Count = self.Verdict_Count+1
                                
                                #Daten
                                self.Daten = [['%.3f' % (time.time()-SequenceStartTime),self.Signal, self.Max_Value-self.Max_Value_Tolerance,self.Max_Value+self.Max_Value_Tolerance, self.Max_Value_Actual]]
                                
                                if clsResult == 1:    
                                    self.Farben.append([black, black, black, black, green])
                                else:
                                    self.Farben.append([black, black, black, black, red])
                                    self.Verdict_Count = self.Verdict_Count+1
                                ```
                            - `Report.AddTable` **AddTable**
                            - `MainLibrary.Exec` **del Listen**
                              - python:
                                ```python
                                self.Spalten = []
                                self.Farben = []
                                self.Daten = []
                                ```
                        - `MainLibrary.Exec` **Exec**
                          - python:
                            ```python
                            if self.Verdict_Count == 0:    
                                self.Verdict_1 = 'Passed'
                                
                            else:
                                self.Verdict_1 = 'Failed'
                            ```
                        - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
                          - attr: State=PrototypeInstance
                          - param `Attributes` (in=True out=False) = `{u'NameInReport': u'_AD_.Signal'}`
                          - param `Message` (in=True out=False) = `Capture and Evaluation: Impulse_Value_and_Duration_Measurement`
                      - `Report.AddText` **Berechnung nicht moeglich**
                      - `Standard.LibraryLinkBlock` **Function_set_clsResult** -> `BCM Common Library.Function_set_clsResult`
                        - param `cls_Result` (in=True out=True) = `0`
                      - `Standard.LibraryLinkBlock` **Function_clsResult_into_Dict** -> `BCM Common Library.Function_clsResult_into_Dict`
                        - param `Prefix` (in=True out=True) = `cls_`
                        - param `Postfix` (in=True out=True) = `_Konstante`
                      - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
                        - attr: State=PrototypeInstance
                        - param `Attributes` (in=True out=False) = `{u'NameInReport': u'_AD_.Signal'}`
                        - param `Message` (in=True out=False) = `Capture and Evaluation: Impulse_Value_and_Duration_Measurement`
                    - `MainLibrary.Exec` **del Listen**
                      - python:
                        ```python
                        self.ZeitenPositiveFlanken = []
                        self.ZeitenNegativeFlanken = []
                        ```
                  - `Report.AddText` **Berechnung nicht moeglich**
                  - `Standard.LibraryLinkBlock` **Function_set_clsResult** -> `BCM Common Library.Function_set_clsResult`
                    - param `cls_Result` (in=True out=True) = `0`
                  - `Standard.LibraryLinkBlock` **Function_clsResult_into_Dict** -> `BCM Common Library.Function_clsResult_into_Dict`
                    - param `Prefix` (in=True out=True) = `cls_`
                    - param `Postfix` (in=True out=True) = `_Impuls`
                  - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
                    - attr: State=PrototypeInstance
                    - param `Attributes` (in=True out=False) = `{u'NameInReport': u'_AD_.Signal'}`
                    - param `Message` (in=True out=False) = `Capture and Evaluation: Impulse_Value_and_Duration_Measurement`
                - `MainLibrary.Exec` **del Listen**
                  - python:
                    ```python
                    self.Signal_Werte = [[],[]]
                    ```
                - `MainLibrary.Serial` **Print Ende**
                  - param `Text` (in=True out=True) = `- 08:37:30 | delta: 623.614 Auswertung Impulsdauer fÃ¼r Signal:  so_sys_Horn_actvHorn beendet!`
                  - `MainLibrary.Exec` **editText**
                    - python:
                      ```python
                      self.Text = '- %s | delta: %.3f Auswertung Impulsdauer für Signal:  %s beendet!' % (time.strftime('%X'),(time.time()-SequenceStartTime),self.Signal)
                      print self.Text
                      print '----------------------------------------------------------------------'
                      ```
