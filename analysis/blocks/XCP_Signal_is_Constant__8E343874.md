# XCP_Signal_is_Constant

Source: `8E343874-CC22-4657-979C-E0FDF8E39A3C.tbx`

- `MainLibrary.Serial` **XCP_Signal_is_Constant**
  - condition: `(_AD_.ReportType != 'kein Plot') `
  - condition: `self.Ergebnis == 1`
  - param `Value` (in=True out=True) = `0.0`
  - `MainLibrary.Serial` **Serial**
    - condition: `(_AD_.ReportType != 'kein Plot') `
    - condition: `self.Ergebnis == 1`
    - `MainLibrary.Exec` **Exec**
      - python:
        ```python
        self.Signal_a2l = XCP_sys_a2l_map.get(str(self.Signal))
        ```
    - `MainLibrary.Serial` **XCP_Signal_is_Constant_with_tolerance**
      - condition: `(_AD_.ReportType != 'kein Plot') `
      - condition: `self.Ergebnis == 1`
      - param `Value` (in=True out=True) = `0`
      - param `Intervall_Start` (in=True out=True) = `0`
      - param `Intervall_Stop` (in=True out=True) = `0`
      - param `Toleranz_in_Prozent` (in=True out=True) = `10`
      - param `ReportType` (in=True out=True) = `Plot einfügen`
      - param `Tolerance_Calculation` (in=True out=False) = `No`
      - `MainLibrary.Serial` **_impl**
        - condition: `(_AD_.ReportType != 'kein Plot') `
        - condition: `self.Ergebnis == 1`
        - param `Mittel` (in=True out=True) = `0.0`
        - param `Ergebnis` (in=True out=True) = `1`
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
        - `Standard.LibraryLinkBlock` **Add_Graph_to_Report** -> `BCM Common Library.Add_Graph_to_Report` **[DISABLED]**
        - `Evaluation.GetCharacteristic` **GetCharacteristic**
        - `MainLibrary.Exec` **calc**
          - python:
            ```python
            if self.Tolerance_Calculation == 'Yes':
                if self.Mittel >= self.Value-self.Tolerance and self.Mittel <= self.Value+self.Tolerance:
                    self.Ergebnis = 1 
                else:
                    self.Ergebnis = 0
            elif self.Tolerance_Calculation == 'No':
                if  self.Mittel == self.Value:
                    self.Ergebnis = 1 
                else:
                    self.Ergebnis = 0
            else:
                pass
            
            print 'Konstante: IST: %f SOLL: %f' % (self.Mittel, self.Value)
            ```
        - `MainLibrary.IfThenElse` **Verdict**
          - condition: `self.Ergebnis == 1`
          - condition: `self.Ergebnis == 1`
          - condition: `self.Ergebnis == 1`
          - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
            - attr: State=PrototypeInstance
            - param `Attributes` (in=True out=False) = `{u'NameInReport': u'_AD_.Signal'}`
            - param `Message` (in=True out=False) = `Capture and Evaluation: Signal_is_Constant`
          - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
            - attr: State=PrototypeInstance
            - param `Attributes` (in=True out=False) = `{u'NameInReport': u'_AD_.Signal'}`
            - param `Message` (in=True out=False) = `Capture and Evaluation: Signal_is_Constant`
        - `Standard.LibraryLinkBlock` **Function_set_clsResult** -> `BCM Common Library.Function_set_clsResult`
          - param `cls_Result` (in=True out=True) = `0`
        - `Standard.LibraryLinkBlock` **Function_clsResult_into_Dict** -> `BCM Common Library.Function_clsResult_into_Dict`
          - param `Prefix` (in=True out=True) = `cls_`
          - param `Postfix` (in=True out=True) = `_Konstante`
        - `MainLibrary.Serial` **ReportGenerierung**
          - param `Spalten` (in=True out=True) = `[]`
          - param `Daten` (in=True out=True) = `[]`
          - param `Farben` (in=True out=True) = `[]`
          - `MainLibrary.Exec` **ReportText**
            - python:
              ```python
              #Spalten
              self.Spalten = ['Time', 'Signal', 'Expected', 'Actual']
              if clsResult == 1:    
                  self.Farben  = [[black, black, black, black]]
                  print 'Result: Passed'
              else:
                  self.Farben  = [[black, black, black, red]]
                  print 'Result: Failed'
              
              #Daten
              self.Daten = [['%.3f' % (time.time()-SequenceStartTime),self.Signal, self.Value, self.Mittel]]
              
              if clsResult == 1:    
                  self.Farben.append([black, black, black, green])
              else:
                  self.Farben.append([black, black, black, red])
              ```
          - `Report.AddTable` **AddTable**
          - `MainLibrary.Exec` **del Listen**
            - python:
              ```python
              self.Spalten = []
              self.Farben = []
              self.Daten = []
              ```
        - `MainLibrary.Exec` **del Listen**
          - python:
            ```python
            self.Signal_Werte = [[],[]]
            ```
        - `MainLibrary.Serial` **Print Ende**
          - param `Text` (in=True out=True) = `- 09:54:45 | delta: 33.371 Auswertung auf Signalverlaufs-Konstante fÃ¼r Signal:  Horn_actvHorn beendet!`
          - `MainLibrary.Exec` **editText**
            - python:
              ```python
              self.Text = '- %s | delta: %.3f Auswertung auf Signalverlaufs-Konstante für Signal:  %s beendet!' % (time.strftime('%X'),(time.time()-SequenceStartTime),self.Signal)
              print self.Text
              print '----------------------------------------------------------------------'
              ```
