# XCP_Raising_n_Falling_Edge

Source: `F4AFDC84-762A-4681-A34F-91391100E828.tbx`

- `MainLibrary.Serial` **XCP_Raising_n_Falling_Edge**
  - condition: `(_AD_.ReportType != 'kein Plot') `
  - condition: `(_AD_.FlankenVorhanden == 'ja') `
  - param `Min_Value` (in=True out=True) = `0.0`
  - param `Max_Value` (in=True out=True) = `0.0`
  - param `n_Rising_edge` (in=True out=True) = `0.0`
  - param `n_Falling_edge` (in=True out=True) = `0.0`
  - param `Interval_Start` (in=True out=True) = `0`
  - param `Interval_Stop` (in=True out=True) = `0`
  - `MainLibrary.Serial` **Serial**
    - condition: `(_AD_.ReportType != 'kein Plot') `
    - condition: `(_AD_.FlankenVorhanden == 'ja') `
    - param `Positive_edge` (in=True out=True) = `0`
    - param `Negative_edge` (in=True out=True) = `0`
    - `MainLibrary.Exec` **Exec**
      - python:
        ```python
        self.Positive_edge = int(self.n_Rising_edge)
        self.Negative_edge = int(self.n_Falling_edge)
        
        self.Signal_a2l = XCP_sys_a2l_map.get(str(self.Signal))
        ```
    - `MainLibrary.Serial` **XCP_Raising_n_Falling_EdgeCounts_and_Max_Min_Values**
      - condition: `(_AD_.ReportType != 'kein Plot') `
      - condition: `(_AD_.FlankenVorhanden == 'ja') `
      - param `Signal` (in=True out=True) = `RX_DWASensor_IRUE_schaerfen`
      - param `nSteigendeFlanken` (in=True out=True) = `1`
      - param `nSteigendeFlankenToleranz` (in=True out=True) = `0`
      - param `nFallendeFlanken` (in=True out=True) = `0`
      - param `nFallendeFlankenToleranz` (in=True out=True) = `0`
      - param `Max_Value` (in=True out=True) = `200`
      - param `Tolerance_Max` (in=True out=True) = `10`
      - param `Min_Value` (in=True out=True) = `100`
      - param `Tolerance_Min` (in=True out=True) = `10`
      - param `Intervall_Start` (in=True out=True) = `0`
      - param `Intervall_Stop` (in=True out=True) = `0`
      - param `ReportType` (in=True out=True) = `Plot einfügen`
      - `MainLibrary.Serial` **Flankenzaehler_Max_Min_Values**
        - condition: `(_AD_.ReportType != 'kein Plot') `
        - condition: `(_AD_.FlankenVorhanden == 'ja') `
        - param `BerechnungMoeglich` (in=True out=True) = `1`
        - param `Signalart` (in=True out=True) = `int`
        - param `FlankenVorhanden` (in=True out=True) = `ja`
        - param `Min_Signal` (in=True out=True) = `0.0`
        - param `Max_Signal` (in=True out=True) = `1.0`
        - param `Ergebnis_Min` (in=True out=True) = `1`
        - param `Ergebnis_Max` (in=True out=True) = `1`
        - param `CaptureResultAll` (in=False out=True) = `{u'XCP_XCP_Event10ms': {u'p_Horn_enaHornWoTerm15': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,...`
        - `MainLibrary.Serial` **_Get_data**
          - `MainLibrary.Serial` **Print Start**
            - param `Text` (in=True out=True) = `Number of edges for signal:  Horn_actvHorn`
            - `MainLibrary.Exec` **editText**
              - python:
                ```python
                print '----------------------------------------------------------------------'
                self.Text = '- %s | delta: %.3f Number of edges for signal:  %s is calculated!' % (time.strftime('%X'),(time.time()-SequenceStartTime),self.Signal)
                print self.Text
                self.Text = 'Number of edges for signal:  %s' % self.Signal
                
                ```
            - `Report.AddText` **AddText**
          - `Standard.LibraryLinkBlock` **XCP_Funktion_calcSignalintervall** -> `BCM Common Library.XCP_Funktion_calcSignalintervall`
            - param `calcStartIntervall` (in=True out=True) = `0`
            - param `calcStoppIntervall` (in=True out=True) = `0`
        - `MainLibrary.IfThenElse` **Plot in Report einfuegen**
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
        - `Evaluation.GetCharacteristic` **GetCharacteristic=Min_Signal**
        - `Evaluation.GetCharacteristic` **GetCharacteristic=Max_Signal**
        - `MainLibrary.Exec` **calcKonstantz**
          - python:
            ```python
            # Validating Max Value and Min Value of signal 
            
            Tolerance_Max_Value = (self.Max_Value/100.0)*self.Tolerance_Max
            Tolerance_Min_Value = (self.Min_Value/100.0)*self.Tolerance_Min
            
            if (self.Min_Value - Tolerance_Min_Value) <= self.Min_Signal <= (self.Min_Value + Tolerance_Min_Value):
                self.Ergebnis_Min = 1 
            ##    print "MIN Ergebnis 1 passed"
            else:
                 self.Ergebnis_Min = 0 
            ##     print  "MIN Ergebnis 0 FAILED"
                 
            if (self.Max_Value - Tolerance_Max_Value) <= self.Max_Signal <= (self.Max_Value + Tolerance_Max_Value):
                self.Ergebnis_Max = 1 
            ##        print "MAX Ergebnis 1 passed"
            else:
                self.Ergebnis_Max = 0 
            ##     print " MAX Ergebnis 0 FAILED "
            
            
            ##print 'Konstante: IST: %f SOLL: %f' % (self.Mittel, self.Konstante)
            
            ##print 'Min_Signal: %f\nMax_Signal: ' % (self.Min_Signal,self.Max_Signal,)
            ##print self.Min_Signal
            ##print self.Max_Signal
            ##print self.Max_Value
            ##print self.Min_Value
            ```
        - `MainLibrary.Serial` **Serial3**
          - `Standard.LibraryLinkBlock` **Function_calcSignalart** -> `BCM Common Library.Function_calcSignalart`
            - param `Signalart` (in=True out=True) = `bool`
          - `Standard.LibraryLinkBlock` **Function_calcSignalBinarisieren** -> `BCM Common Library.Function_calcSignalBinarisieren`
            - param `Schwellwert` (in=True out=True) = `0.0`
          - `Standard.LibraryLinkBlock` **Function_calcFlankenVorhanden** -> `BCM Common Library.Function_calcFlankenVorhanden`
            - param `Schwellwert` (in=True out=True) = `0.5`
            - param `FlankenVorhanden` (in=True out=True) = `ja`
        - `MainLibrary.Serial` **Serial**
          - condition: `(_AD_.FlankenVorhanden == 'ja') `
          - `MainLibrary.IfThenElse` **Berechnung moeglich**
            - condition: `(_AD_.FlankenVorhanden == 'ja') `
            - condition: `(_AD_.FlankenVorhanden == 'ja') `
            - condition: `(_AD_.FlankenVorhanden == 'ja') `
            - `MainLibrary.Serial` **_impl**
              - param `Ergebnis` (in=True out=True) = `1`
              - param `ZeitenPositiveFlanken` (in=True out=True) = `[]`
              - param `ZeitenNegativeFlanken` (in=True out=True) = `[]`
              - param `AnzahlPositiveFlanken` (in=True out=True) = `1`
              - param `AnzahlNegativeFlanken` (in=True out=True) = `0`
              - param `ErgebnisPositiveFlanken` (in=True out=True) = `1`
              - param `ErgebnisNegativeFlanken` (in=True out=True) = `1`
              - param `Ergebnis_1` (in=True out=True) = `1`
              - param `Verdict_1` (in=True out=True) = `Passed`
              - `Standard.LibraryLinkBlock` **Function_calcAnzahlPositionFlanken** -> `BCM Common Library.Function_calcAnzahlPositionFlanken`
                - param `Schwellwert` (in=True out=True) = `0.5`
                - param `ZeitenNegativeFlanken` (in=True out=True) = `[3.715, 4.515, 5.316, 6.115, 6.915, 7.716, 8.515, 9.316, 10.115, 10.915, 11.716, 12.516, 13.316, 14.116, 14.916, 15.716, 16.516, 17.316, 18.116, 18.916, 19.716, 20.516, 21.315, 22.115, 22.915, 23.716, 24.515, 25.316, 26.115, 26.915, 27.715, 28.315]`
                - param `AnzahlPositiveFlanken` (in=True out=True) = `32`
                - param `AnzahlNegativeFlanken` (in=True out=True) = `32`
                - param `ZeitenPositiveFlanken` (in=True out=True) = `[3.303, 4.103, 4.903, 5.703, 6.503, 7.303, 8.103, 8.903, 9.703, 10.503, 11.303, 12.103, 12.903, 13.703, 14.503, 15.303, 16.103, 16.903, 17.703, 18.503, 19.303, 20.103, 20.903, 21.703, 22.503, 23.303, 24.103, 24.903, 25.703, 26.503, 27.303, 28.103]`
              - `MainLibrary.Exec` **calcFlanken**
                - python:
                  ```python
                  if  (self.nSteigendeFlanken >= self.AnzahlPositiveFlanken - self.nSteigendeFlankenToleranz and\
                       self.nSteigendeFlanken <= self.AnzahlPositiveFlanken + self.nSteigendeFlankenToleranz)   \
                      and\
                      (self.nFallendeFlanken  >= self.AnzahlNegativeFlanken - self.nFallendeFlankenToleranz  and\
                       self.nFallendeFlanken  <= self.AnzahlNegativeFlanken + self.nFallendeFlankenToleranz)   :
                       self.Ergebnis_1                = 1 
                       self.ErgebnisPositiveFlanken = 1
                       self.ErgebnisNegativeFlanken = 1
                  elif ((self.nSteigendeFlanken > self.AnzahlPositiveFlanken + self.nSteigendeFlankenToleranz) or\
                        (self.nSteigendeFlanken < self.AnzahlPositiveFlanken - self.nSteigendeFlankenToleranz))  \
                       and\
                       (self.nFallendeFlanken  >= self.AnzahlNegativeFlanken - self.nFallendeFlankenToleranz) and\
                       (self.nFallendeFlanken  <= self.AnzahlNegativeFlanken + self.nFallendeFlankenToleranz):
                        self.Ergebnis_1                = 0 
                        self.ErgebnisPositiveFlanken = 0
                        self.ErgebnisNegativeFlanken = 1
                  elif (self.nSteigendeFlanken >= self.AnzahlPositiveFlanken - self.nSteigendeFlankenToleranz) and\
                       (self.nSteigendeFlanken <= self.AnzahlPositiveFlanken + self.nSteigendeFlankenToleranz)    \
                       and\
                       ((self.nFallendeFlanken  < self.AnzahlNegativeFlanken - self.nFallendeFlankenToleranz) or\
                        (self.nFallendeFlanken  > self.AnzahlNegativeFlanken + self.nFallendeFlankenToleranz)):
                        self.Ergebnis_1                = 0 
                        self.ErgebnisPositiveFlanken = 1
                        self.ErgebnisNegativeFlanken = 0
                  else:
                        self.Ergebnis_1              = 0 
                        self.ErgebnisPositiveFlanken = 0
                        self.ErgebnisNegativeFlanken = 0
                        
                  print "Inside function self.Ergebnis_1:"
                  print self.Ergebnis_1
                  
                  ```
              - `MainLibrary.Serial` **ReportGenerierung**
                - param `Spalten` (in=True out=True) = `[]`
                - param `Daten` (in=True out=True) = `[]`
                - param `Farben` (in=True out=True) = `[]`
                - param `Spalten_1` (in=True out=True) = `[]`
                - param `Daten_1` (in=True out=True) = `[]`
                - param `Farben_1` (in=True out=True) = `[]`
                - param `Spalten_2` (in=True out=True) = `[]`
                - param `Daten_2` (in=True out=True) = `[]`
                - param `Farben_2` (in=True out=True) = `[]`
                - `MainLibrary.Serial` **Funktion_set_clsResult**
                  - param `cls_Result` (in=True out=True) = `0`
                  - param `clsResult_1` (in=True out=True) = `0`
                  - `MainLibrary.Serial` **Serial**
                    - `MainLibrary.Exec` **calcResult**
                      - python:
                        ```python
                        ####clsResult = self.cls_Result
                        ##clsResult_1 = self.Ergebnis_1
                        ####print 'self.Ergebnis_1:'
                        ####print self.Ergebnis_1
                        ##clsResult = Ergebnis
                        if self.cls_Result == 1 and self.clsResult_1 == 1:
                            clsResult = 1
                        else:
                            clsResult = 0
                            
                        print clsResult
                        ```
                  - `MainLibrary.Exec` **ReportText**
                    - python:
                      ```python
                      #Module to determine the number of edges of a signal 
                      #Spalten
                      self.Spalten = ['Time [sec]', 'Signal', 'Expected Edge Counts', 'Tolerance', 'Actual Edge Counts']
                      if self.Ergebnis_1 == 1:    
                          self.Farben  = [[black, black, black, black, black]]
                          print 'Result: Passed'
                      else:
                          self.Farben  = [[black, black, black, black, black]]
                          print 'Result: Failed'
                      #Daten
                      self.Daten = [['%.3f' % (time.time()-SequenceStartTime),self.Signal , 'positive Edges =  %s' % self.nSteigendeFlanken, self.nSteigendeFlankenToleranz, self.AnzahlPositiveFlanken],
                                    ['%.3f' % (time.time()-SequenceStartTime),self.Signal , 'negative Edges =  %s' % self.nFallendeFlanken , self.nFallendeFlankenToleranz ,self.AnzahlNegativeFlanken]]
                                    
                      if self.Ergebnis_1 == 1:    
                          self.Farben.append([black, black, black, black, green])
                          self.Farben.append([black, black, black, black, green])
                          self.Verdict_1 = 'Passed'
                      elif self.ErgebnisPositiveFlanken == 1 and self.ErgebnisNegativeFlanken == 0:
                          self.Farben.append([black, black, black, black, green])
                          self.Farben.append([black, black, black, black, red])
                          self.Verdict_1 = 'Failed'
                      elif self.ErgebnisPositiveFlanken == 0 and self.ErgebnisNegativeFlanken == 1:
                          self.Farben.append([black, black, black, black, red])
                          self.Farben.append([black, black, black, black, green])
                          self.Verdict_1 = 'Failed'
                      elif self.ErgebnisPositiveFlanken == 0 and self.ErgebnisNegativeFlanken == 0:
                          self.Farben.append([black, black, black, black, red])
                          self.Farben.append([black, black, black, black, red])
                          self.Verdict_1 = 'Failed'
                          
                      #*******************print MIN values ****************************************
                      
                      self.Spalten_1 = ['Time [sec]', 'Signal','Expected_Min_Value','Actual_Min_value']
                      if self.Ergebnis_Min == 1:    
                          self.Farben_1  = [[black, black,green,green]]
                          print 'Result: Passed'
                      else:
                          self.Farben_1  = [[black, black,red,red]]
                          print 'Result: Failed'
                      
                      #Daten
                      self.Daten_1 = [['%.3f' % (time.time()-SequenceStartTime),self.Signal ,self.Min_Value,self.Min_Signal]]
                      
                      if self.Ergebnis_Min == 1:    
                          self.Farben_1.append([black, black,green,green])
                          print 'Result: Passed'
                      else:
                          self.Farben_1.append([black, black,red,red])
                          print 'Result: Failed'
                      #*********************print Max vales ****************************#
                      
                      self.Spalten_2 = ['Time [sec]', 'Signal','Expected_Max_Value','Actual_Max_Value']
                      if self.Ergebnis_Max== 1:    
                          self.Farben_2  = [[black, black,green,green]]
                          print 'Result: Passed'
                      else:
                          self.Farben_2  = [[black, black,red,red]]
                          print 'Result: Failed'
                      
                      #Daten
                      self.Daten_2 = [['%.3f' % (time.time()-SequenceStartTime),self.Signal ,self.Max_Value,self.Max_Signal]]
                      
                      if self.Ergebnis_Max == 1:    
                          self.Farben_2.append([black, black,green,green])
                          print 'Result: Passed'
                      else:
                          self.Farben_2.append([black, black,red,red])
                          print 'Result: Failed'
                      # Module to determine  Result of Max and MIN value of signal 
                      
                      if self.Ergebnis_Max == 1 and self.Ergebnis_Min == 1:
                          self.Ergebnis=1
                      
                      else:
                          self.Ergebnis=0
                      
                      #Final Result of interface
                      
                      if clsResult == 1:
                          print "Final Resut:Passed"
                      else:
                          print "Final Resutl:Failed"
                      
                      ```
                - `Standard.LibraryLinkBlock` **Function_clsResult_into_Dict** -> `BCM Common Library.Function_clsResult_into_Dict`
                  - param `Prefix` (in=True out=True) = `cls_`
                  - param `Postfix` (in=True out=True) = `_Konstante`
                - `Report.AddTable` **AddTable**
                - `Report.AddTable` **AddTable1**
                - `Report.AddTable` **AddTable2**
                - `MainLibrary.Exec` **del Listen**
                  - python:
                    ```python
                    self.Spalten = []
                    self.Farben = []
                    self.Daten = []
                    self.Spalten_2 = []
                    self.Farben_2= []
                    self.Daten_2 = []
                    self.Spalten_1 = []
                    self.Farben_1= []
                    self.Daten_1 = []
                    ```
              - `MainLibrary.Exec` **del Listen**
                - python:
                  ```python
                  self.ZeitenPositiveFlanken = []
                  self.ZeitenNegativeFlanken = []
                  ```
              - `MetaTemplate.Frame` **AddVerdict** -> `Test Builder.AddVerdict`
                - attr: State=PrototypeInstance
                - param `Attributes` (in=True out=False) = `{u'NameInReport': u'_AD_.Signal'}`
                - param `Message` (in=True out=False) = `Capture and Evaluation: Raising_n_Falling_EdgeCounts_and_Max_Min_Values`
            - `MainLibrary.Serial` **_impl**
              - param `Ergebnis` (in=True out=True) = `1`
              - `Report.AddText` **Berechnung nicht moeglich**
              - `Standard.LibraryLinkBlock` **Function_set_clsResult** -> `BCM Common Library.Function_set_clsResult`
                - param `cls_Result` (in=True out=True) = `0`
              - `Standard.LibraryLinkBlock` **Function_clsResult_into_Dict** -> `BCM Common Library.Function_clsResult_into_Dict`
                - param `Prefix` (in=True out=True) = `cls_`
                - param `Postfix` (in=True out=True) = `_Konstante`
              - `MetaTemplate.Frame` **AddVerdict** -> `Test Builder.AddVerdict`
                - attr: State=PrototypeInstance
                - param `Attributes` (in=True out=False) = `{u'NameInReport': u'_AD_.Signal'}`
                - param `Message` (in=True out=False) = `Capture and Evaluation: Raising_n_Falling_EdgeCounts_and_Max_Min_Values`
          - `MainLibrary.Exec` **del Listen**
            - python:
              ```python
              self.Signal_Werte = [[],[]]
              ```
          - `MainLibrary.Serial` **Print Ende**
            - param `Text` (in=True out=True) = `- 09:27:34 | delta: 84801.554 Berechnung Anzahl Flanken fÃ¼r Signal:  Horn_actvHorn beendet!`
            - `MainLibrary.Exec` **editText**
              - python:
                ```python
                self.Text = '- %s | delta: %.3f Berechnung Anzahl Flanken für Signal:  %s beendet!' % (time.strftime('%X'),(time.time()-SequenceStartTime),self.Signal)
                print self.Text
                print '----------------------------------------------------------------------'
                print  'final clsResult'
                print  clsResult
                ```
