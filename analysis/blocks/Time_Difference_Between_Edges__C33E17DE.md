# Time_Difference_Between_Edges

Source: `C33E17DE-F3C3-4C85-A84E-1B54B41DA4B1.tbx`

- `MainLibrary.Serial` **Time_Difference_Between_Edges**
  - condition: `(_AD_.Sig1Flanken == 'ja') and (_AD_.Sig2Flanken == 'ja') `
  - condition: `(_AD_.ReportType != 'kein Plot') `
  - condition: `(_AD_.Sig1Flanken == 'ja') and (_AD_.Sig2Flanken == 'ja') `
  - param `Signal_1` (in=True out=True) = `LED_Taster1`
  - param `Signal_1_Flanke` (in=True out=True) = `1pos`
  - param `Signal_2` (in=True out=True) = `LED_Taster2`
  - param `Signal_2_Flanke` (in=True out=True) = `1pos`
  - param `Delta_Zeit_Soll` (in=True out=True) = `0.1`
  - param `Toleranz` (in=True out=True) = `0.01`
  - param `ReportType` (in=True out=True) = `Plot einfügen`
  - param `Intervall_Start` (in=True out=True) = `0`
  - param `Intervall_Stop` (in=True out=True) = `0`
  - `MainLibrary.Serial` **_impl**
    - condition: `(_AD_.Sig1Flanken == 'ja') and (_AD_.Sig2Flanken == 'ja') `
    - condition: `(_AD_.ReportType != 'kein Plot') `
    - condition: `(_AD_.Sig1Flanken == 'ja') and (_AD_.Sig2Flanken == 'ja') `
    - param `Signal_1_negFlanken` (in=1 out=0) = `[1.2820000000010623]`
    - param `Signal_1_posFlanken` (in=1 out=0) = `[]`
    - param `Ergebnis` (in=True out=True) = `0`
    - param `clsName` (in=True out=True) = `si_sys_actvTermSInp_State_so_sys_WiprWshr_reqFrntPmp`
    - param `Signal_2_negFlanken` (in=True out=True) = `[1.3180000000011205]`
    - param `Signal_2_posFlanken` (in=True out=True) = `[1.125]`
    - param `dTime_Ist` (in=True out=True) = `0.03600000000005821`
    - param `Sig1Flanken` (in=True out=True) = `ja`
    - param `Sig2Flanken` (in=True out=True) = `ja`
    - param `Signalart` (in=True out=True) = `int`
    - param `Schwellwert` (in=True out=True) = `0.1`
    - param `min_val` (in=True out=True) = `0.9`
    - param `max_val` (in=True out=True) = `1.1`
    - param `Raster_XCP` (in=True out=True) = `2ms time synchronous`
    - `MainLibrary.Exec` **del Listen** **[DISABLED]**
      - python:
        ```python
        self.Signal_Werte = [[],[]]
        ```
    - `MainLibrary.Serial` **Function_calc_Signalintervall**
      - param `calcStartIntervall` (in=True out=True) = `0`
      - param `calcStoppIntervall` (in=True out=True) = `0`
      - `MainLibrary.Serial` **_impl**
        - `MainLibrary.Serial` **GetSignalFrom_Dictionary_Captured_Result**
          - param `Dictionary` (in=True out=True) = `{}`
          - `MainLibrary.Exec` **Exec**
            - python:
              ```python
              dict = self.Dictionary_Captured_Result
              signal = ''
              
              if ((self.calcSignalName.startswith('si_')) or (self.calcSignalName.startswith('so_'))):
                      dict = self.Dictionary_Captured_Result
                      signal = self.calcSignalName
                      self.calcSignalWerte = dict[signal]
              else:
                  dict1 = self.Result_Dict_XCP
                  signal = XCP_sys_a2l_map.get(str(self.calcSignalName))
                  raster = "XCP_"+self.Raster_XCP
                  dict = dict1[raster]
                  self.calcSignalWerte = [dict['xAxis'],dict[signal]]
              ```
        - `MainLibrary.Exec` **calcIntervall**
          - python:
            ```python
            if  self.calcStartIntervall != self.calcStoppIntervall      and \
                self.calcStartIntervall < self.calcStoppIntervall       and \
                self.calcStartIntervall >= 0                            and \
                self.calcStoppIntervall <= len(self.calcSignalWerte[0])   :
                print u'Intervall für Signal %s wird auf %d Werte beschnitten.' % (self.calcSignalName, self.calcStoppIntervall-self.calcStartIntervall)
                self.calcSignalWerte = [self.calcSignalWerte[0][self.calcStartIntervall:self.calcStoppIntervall],self.calcSignalWerte[1][self.calcStartIntervall:self.calcStoppIntervall]]
            elif self.calcStartIntervall > self.calcStoppIntervall:
                print u'Intervall für Signal %s wird auf %d Werte beschnitten.' % (self.calcSignalName, len(self.calcSignalWerte[0])-self.calcStartIntervall)
                self.calcSignalWerte = [self.calcSignalWerte[0][self.calcStartIntervall:],self.calcSignalWerte[1][self.calcStartIntervall:]]
            else:
                print u'Intervall für Signal %s wird nicht beschnitten. Es werden %d Werte zur Verfügung gestellt' % (self.calcSignalName, len(self.calcSignalWerte[0]))
            
            ```
    - `Standard.LibraryLinkBlock` **Function_MesswerteReduzieren** -> `BCM Common Library.Function_MesswerteReduzieren`
    - `MainLibrary.Serial` **Function_calc_Signalintervall1**
      - param `calcStartIntervall` (in=True out=True) = `0`
      - param `calcStoppIntervall` (in=True out=True) = `0`
      - `MainLibrary.Serial` **_impl**
        - `MainLibrary.Serial` **GetSignalFrom_Dictionary_Captured_Result**
          - param `Dictionary` (in=True out=True) = `{}`
          - `MainLibrary.Exec` **Exec**
            - python:
              ```python
              dict = self.Dictionary_Captured_Result
              signal = ''
              
              if ((self.calcSignalName.startswith('si_')) or (self.calcSignalName.startswith('so_'))):
                      dict = self.Dictionary_Captured_Result
                      signal = self.calcSignalName
                      self.calcSignalWerte = dict[signal]
              else:
                  dict1 = self.Result_Dict_XCP
                  signal = XCP_sys_a2l_map.get(str(self.calcSignalName))
                  raster = "XCP_"+self.Raster_XCP
                  dict = dict1[raster]
                  self.calcSignalWerte = [dict['xAxis'],dict[signal]]
              ```
        - `MainLibrary.Exec` **calcIntervall**
          - python:
            ```python
            if  self.calcStartIntervall != self.calcStoppIntervall      and \
                self.calcStartIntervall < self.calcStoppIntervall       and \
                self.calcStartIntervall >= 0                            and \
                self.calcStoppIntervall <= len(self.calcSignalWerte[0])   :
                print u'Intervall für Signal %s wird auf %d Werte beschnitten.' % (self.calcSignalName, self.calcStoppIntervall-self.calcStartIntervall)
                self.calcSignalWerte = [self.calcSignalWerte[0][self.calcStartIntervall:self.calcStoppIntervall],self.calcSignalWerte[1][self.calcStartIntervall:self.calcStoppIntervall]]
            elif self.calcStartIntervall > self.calcStoppIntervall:
                print u'Intervall für Signal %s wird auf %d Werte beschnitten.' % (self.calcSignalName, len(self.calcSignalWerte[0])-self.calcStartIntervall)
                self.calcSignalWerte = [self.calcSignalWerte[0][self.calcStartIntervall:],self.calcSignalWerte[1][self.calcStartIntervall:]]
            else:
                print u'Intervall für Signal %s wird nicht beschnitten. Es werden %d Werte zur Verfügung gestellt' % (self.calcSignalName, len(self.calcSignalWerte[0]))
            
            ```
    - `Standard.LibraryLinkBlock` **Function_MesswerteReduzieren1** -> `BCM Common Library.Function_MesswerteReduzieren`
    - `Standard.LibraryLinkBlock` **Funktion_calcFlankenVorhanden_Signal_1** -> `BCM Common Library.Function_calcFlankenVorhanden`
      - param `Schwellwert` (in=True out=True) = `0.5`
      - param `FlankenVorhanden` (in=True out=True) = `ja`
    - `Standard.LibraryLinkBlock` **Funktion_calcFlankenVorhanden_Signal_2** -> `BCM Common Library.Function_calcFlankenVorhanden`
      - param `Schwellwert` (in=True out=True) = `0.5`
      - param `FlankenVorhanden` (in=True out=True) = `ja`
    - `MainLibrary.IfThenElse` **IfThenElse**
      - condition: `(_AD_.Sig1Flanken == 'ja') and (_AD_.Sig2Flanken == 'ja') `
      - condition: `(_AD_.Sig1Flanken == 'ja') and (_AD_.Sig2Flanken == 'ja') `
      - condition: `(_AD_.Sig1Flanken == 'ja') and (_AD_.Sig2Flanken == 'ja') `
      - `MainLibrary.Serial` **Auswertung moeglich**
        - `Standard.LibraryLinkBlock` **Function_calcAnzahlPositionFlanken** -> `BCM Common Library.Function_calcAnzahlPositionFlanken`
          - param `Schwellwert` (in=True out=True) = `0.5`
          - param `ZeitenNegativeFlanken` (in=True out=True) = `[3.715, 4.515, 5.316, 6.115, 6.915, 7.716, 8.515, 9.316, 10.115, 10.915, 11.716, 12.516, 13.316, 14.116, 14.916, 15.716, 16.516, 17.316, 18.116, 18.916, 19.716, 20.516, 21.315, 22.115, 22.915, 23.716, 24.515, 25.316, 26.115, 26.915, 27.715, 28.315]`
          - param `AnzahlPositiveFlanken` (in=True out=True) = `0`
          - param `AnzahlNegativeFlanken` (in=True out=True) = `1`
          - param `ZeitenPositiveFlanken` (in=True out=True) = `[3.303, 4.103, 4.903, 5.703, 6.503, 7.303, 8.103, 8.903, 9.703, 10.503, 11.303, 12.103, 12.903, 13.703, 14.503, 15.303, 16.103, 16.903, 17.703, 18.503, 19.303, 20.103, 20.903, 21.703, 22.503, 23.303, 24.103, 24.903, 25.703, 26.503, 27.303, 28.103]`
        - `Standard.LibraryLinkBlock` **Function_calcAnzahlPositionFlanken1** -> `BCM Common Library.Function_calcAnzahlPositionFlanken`
          - param `Schwellwert` (in=True out=True) = `0.5`
          - param `ZeitenNegativeFlanken` (in=True out=True) = `[3.715, 4.515, 5.316, 6.115, 6.915, 7.716, 8.515, 9.316, 10.115, 10.915, 11.716, 12.516, 13.316, 14.116, 14.916, 15.716, 16.516, 17.316, 18.116, 18.916, 19.716, 20.516, 21.315, 22.115, 22.915, 23.716, 24.515, 25.316, 26.115, 26.915, 27.715, 28.315]`
          - param `AnzahlPositiveFlanken` (in=True out=True) = `1`
          - param `AnzahlNegativeFlanken` (in=True out=True) = `1`
          - param `ZeitenPositiveFlanken` (in=True out=True) = `[3.303, 4.103, 4.903, 5.703, 6.503, 7.303, 8.103, 8.903, 9.703, 10.503, 11.303, 12.103, 12.903, 13.703, 14.503, 15.303, 16.103, 16.903, 17.703, 18.503, 19.303, 20.103, 20.903, 21.703, 22.503, 23.303, 24.103, 24.903, 25.703, 26.503, 27.303, 28.103]`
        - `MainLibrary.Exec` **calc**
          - python:
            ```python
            Filter = ['0','1','2','3','4','5','6','7','8','9']
            #import math as e
            Zahl = '0'
            self.min_val = 0
            self.max_val = 0
            for Buchstabe in self.Signal_1_Flanke:
                if Buchstabe in Filter:
                    Zahl = Zahl + Buchstabe
            Zeit_1 = 0.0
            if self.Signal_1_Flanke.find('n') != -1 or self.Signal_1_Flanke.find('N') != -1:
                try:
                    Zeit_1 = self.Signal_1_negFlanken[int(Zahl)-1]
                except:
                    print "Gesuchte Flanke nicht vorhanden!"
                    self.Sig1Flanken = 'nein'
            else:
                try:
                    Zeit_1 = self.Signal_1_posFlanken[int(Zahl)-1]
                except:
                    print "Gesuchte Flanke nicht vorhanden!"
                    self.Sig1Flanken = 'nein'
            
            Zahl = '0'
            for Buchstabe in self.Signal_2_Flanke:
                if Buchstabe in Filter:
                    Zahl = Zahl + Buchstabe
            
            Zeit_2 = 0.0
            if self.Signal_2_Flanke.find('n') != -1 or self.Signal_2_Flanke.find('N') != -1:
                try:
                    Zeit_2 = self.Signal_2_negFlanken[int(Zahl)-1]
                except:
                    print "Gesuchte Flanke nicht vorhanden!"
                    self.Sig2Flanken = 'nein'
            else:
                try:
                    Zeit_2 = self.Signal_2_posFlanken[int(Zahl)-1]
                except:
                    print "Gesuchte Flanke nicht vorhanden!"
                    self.Sig2Flanken = 'nein'
                    
            dTime = Zeit_2-Zeit_1
            #dTime = e.fabs(dTime)
            dTime = abs(dTime)
            self.dTime_Ist = dTime
            
            self.min_val=self.Delta_Zeit_Soll-self.Toleranz
            self.max_val=self.Delta_Zeit_Soll+self.Toleranz
            
            if round(dTime,3) >= round(self.min_val,3) and round(dTime,3) <= round(self.max_val,3):
                self.Ergebnis = 1
            else:
                self.Ergebnis = 0
            
            print 'Delta t beträgt: %f sec.' % dTime
            
            self.clsName = self.Signal_1 + '_' + self.Signal_2
            
            del dTime, Filter, Zahl, Zeit_1, Zeit_2
            ```
      - `MainLibrary.Exec` **Exec**
        - python:
          ```python
          self.Ergebnis = 0
          ```
    - `Standard.LibraryLinkBlock` **Function_set_clsResult** -> `BCM Common Library.Function_set_clsResult`
      - param `cls_Result` (in=True out=True) = `0`
    - `Standard.LibraryLinkBlock` **Function_clsResult_into_Dict** -> `BCM Common Library.Function_clsResult_into_Dict`
      - param `Prefix` (in=True out=True) = `cls_`
      - param `Postfix` (in=True out=True) = `_Konstante`
    - `MainLibrary.IfThenElse` **Plot in Report einfuegen**
      - condition: `(_AD_.ReportType != 'kein Plot') `
      - condition: `(_AD_.ReportType != 'kein Plot') `
      - condition: `(_AD_.ReportType != 'kein Plot') `
      - `Evaluation.AddSignalToReport` **AddSignalToReport**
      - `Evaluation.AddSignalToReport` **AddSignalToReport1**
      - `MainLibrary.Exec` **print**
        - python:
          ```python
          print 'Plot wurde zu Report hinzugefügt.'
          ```
      - `Operation` **Operation**
    - `Standard.LibraryLinkBlock` **Add_Graph_to_Report** -> `BCM Common Library.Add_Graph_to_Report` **[DISABLED]**
    - `MainLibrary.IfThenElse` **IfThenElse1**
      - condition: `(_AD_.Sig1Flanken == 'ja') and (_AD_.Sig2Flanken == 'ja') `
      - condition: `(_AD_.Sig1Flanken == 'ja') and (_AD_.Sig2Flanken == 'ja') `
      - condition: `(_AD_.Sig1Flanken == 'ja') and (_AD_.Sig2Flanken == 'ja') `
      - `MainLibrary.Serial` **Auswertung moeglich**
        - `MainLibrary.Serial` **ReportGenerierung**
          - param `Spalten` (in=True out=True) = `[]`
          - param `Daten` (in=True out=True) = `[]`
          - param `Farben` (in=True out=True) = `[]`
          - `MainLibrary.Exec` **ReportText**
            - python:
              ```python
              #Spalten
              self.Spalten = ['Zeit [sec]', 'Signale', 'Soll delta t [sec]','min_val','max_val', 'Ist delta t [sec]']
              if clsResult == 1:    
                  self.Farben  = [[black, black, black,black,black, black]]
                  print 'Result: Passed'
                  self.Verdict_1 = 'Passed'
              
              else:
                  self.Farben  = [[black, black, black,black,black, red]]
                  print 'Result: Failed'
                  self.Verdict_1 = 'Failed'
              
              #Daten
              self.Daten = [['%.3f' % (time.time()-SequenceStartTime),'Signal 1: %s %s  Signal 2: %s %s' % (self.Signal_1, self.Signal_1_Flanke, self.Signal_2, self.Signal_2_Flanke), '%.3f' % self.Delta_Zeit_Soll, '%.3f' % self.min_val, '%.3f' % self.max_val, '%.3f' % abs(self.dTime_Ist)]]
              
              if clsResult == 1:    
                  self.Farben.append([black, black, black,black,black, green])
              else:
                  self.Farben.append([black, black, black,black,black, red])
              ```
          - `Report.AddTable` **AddTable**
          - `MainLibrary.Exec` **del Listen**
            - python:
              ```python
              self.Spalten = []
              self.Farben = []
              self.Daten = []
              ```
        - `MetaTemplate.Frame` **AddVerdict** -> `Test Builder.AddVerdict`
          - attr: State=PrototypeInstance
          - param `Attributes` (in=True out=False) = `{}`
          - param `Message` (in=True out=False) = `Capture and Evaluation: Time_Difference_Between_Edges`
      - `Report.AddText` **AddText**
      - `MetaTemplate.Frame` **AddVerdict** -> `Test Builder.AddVerdict`
        - attr: State=PrototypeInstance
        - param `Attributes` (in=True out=False) = `{}`
        - param `Message` (in=True out=False) = `Capture and Evaluation: Time_Difference_Between_Edges`
    - `MainLibrary.Exec` **del Listen1** **[DISABLED]**
      - python:
        ```python
        self.Signal_Werte = [[],[]]
        ```
