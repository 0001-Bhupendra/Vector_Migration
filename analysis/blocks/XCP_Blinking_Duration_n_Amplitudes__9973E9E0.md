# XCP_Blinking_Duration_n_Amplitudes

Source: `9973E9E0-F927-4BD6-BF8C-1E569D116DA7.tbx`

- `MainLibrary.Serial` **XCP_Blinking_Duration_n_Amplitudes**
  - condition: `(_AD_.ReportType != 'kein Plot') `
  - condition: `(_AD_.FlankenVorhanden == 'ja') `
  - condition: `(_AD_.BerechnungMoeglich == 1) `
  - param `Signal` (in=True out=True) = `BlinkerVL_DC`
  - param `Low_Time` (in=True out=True) = `0.4`
  - param `Value_Low_Time` (in=True out=True) = `0`
  - param `Operator_Low_Time` (in=True out=True) = `Equal`
  - param `High_Time` (in=True out=True) = `0.4`
  - param `Value_High_Time` (in=True out=True) = `100`
  - param `Operator_High_Time` (in=True out=True) = `equal`
  - param `Toleranz_in_Prozent` (in=True out=True) = `10`
  - param `Intervall_Start` (in=True out=True) = `4000`
  - param `Intervall_Stop` (in=True out=True) = `8000`
  - param `ReportType` (in=True out=True) = `Plot einfügen`
  - param `Schwellwert` (in=True out=True) = `0.0`
  - `MainLibrary.Serial` **_impl**
    - condition: `(_AD_.ReportType != 'kein Plot') `
    - condition: `(_AD_.FlankenVorhanden == 'ja') `
    - condition: `(_AD_.BerechnungMoeglich == 1) `
    - param `BerechnungMoeglich` (in=True out=True) = `1`
    - param `Signalart` (in=True out=True) = `int`
    - param `FlankenVorhanden` (in=True out=True) = `ja`
    - `MainLibrary.Serial` **Print Start**
      - param `Text` (in=True out=True) = `Auswertung PWM-Messung für Signal:  HiL_In_DWA_Horn`
      - `MainLibrary.Exec` **editText**
        - python:
          ```python
          print '----------------------------------------------------------------------'
          self.Text = '- %s | delta: %.3f Auswertung PWM-Messung für Signal:  %s gestartet!' % (time.strftime('%X'),(time.time()-SequenceStartTime),self.Signal)
          print self.Text
          self.Text = 'Auswertung PWM-Messung für Signal:  %s' % self.Signal
          
          ```
      - `Report.AddText` **AddText**
    - `Standard.LibraryLinkBlock` **XCP_Funktion_calcSignalintervall** -> `Project Library.XCP_Funktion_calcSignalintervall`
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
    - `MainLibrary.Exec` **Operation filter**
      - python:
        ```python
        print self.Operator_Low_Time
        print self.Operator_High_Time
            
        if self.Operator_Low_Time =='Equal':
            print " low eqaulvalue:"
            Equal=1
            print Equal
        else:
            Equal=6
            print "FAIL"
            print Equal
            
        if self.Operator_Low_Time =='Greater equal':
            LT_Greater_equal=3
            print " Operator_Low_Time :Greater equal"
            print LT_Greater_equal
            
        if self.Operator_Low_Time =='Less equal':
            LT_Less_equal =2
            print " Operator_Low_Time :Less equal"
            print LT_Less_equal 
        
            
        if self.Operator_High_Time =='equal':
            H_equal=0
            equal=1
            H_equal=equal
            print "Operator_High_Time:H_equal value"
            print H_equal
        else:
             H_equal=0
             equal=7
             H_equal=equal
             print "Operator_High_Time:H_equal value"
             print H_equal
            
        if self.Operator_High_Time =='Less equal':
            Less_equal=2
            print "Operator_High_Time:Less equal value"
            print Less_equal
                 
        if self.Operator_High_Time =='Greater equal':
            Greater_equal=3
            print "Operator_High_Time:Greater equal value"
            print Greater_equal
            
        print"Equal value before entering condtion:Low and Hight time operator"
        print Equal
        print H_equal
        
        if ((Equal ==H_equal)or (Equal ==1 and Less_equal==2) or (Equal==1 and Greater_equal== 3) or (H_equal==1 and LT_Less_equal ==2)or (H_equal==1 and LT_Greater_equal ==3)or (LT_Less_equal !=2 and LT_Greater_equal!=3)):
            Operator_selection=1
            print "output fileterd properly "   
            print Operator_selection
        else:
                print"enter correct manner"
                Operator_selection=0
                print Operator_selection
                
        
        
        
        
        
        
        
        
        ```
    - `Evaluation.GetCharacteristic` **GetCharacteristic=Min_Signal**
    - `Evaluation.GetCharacteristic` **GetCharacteristic=Max_Signal**
    - `MainLibrary.Exec` **calcKonstantz**
      - python:
        ```python
        if  self.Min_Signal == self.Value_Low_Time:
            self.Ergebnis_Min = 1 
            print "MIN Ergebnis 1 passed"
        else:
             self.Ergebnis_Min = 0 
             print  "MIN Ergebnis 0 FAILED"
             
        if  self.Max_Signal == self.Value_High_Time:
                self.Ergebnis_Max = 1 
                print "MAX Ergebnis 1 passed"
        else:
             self.Ergebnis_Max = 0 
             print " MAX Ergebnis 0 FAILED "
        
        
        ##print 'Konstante: IST: %f SOLL: %f' % (self.Mittel, self.Konstante)
        
        print 'Min_Signal: %f\nMax_Signal: %f\nValue_Low_Time:%f\nValue_High_Time:%f\n' % (self.Min_Signal,self.Max_Signal,self.Value_Low_Time,self.Value_High_Time,)
        ##print self.Value_Low_Time
        ##print self.Value_High_Time
        ##print self.Min_Signal
        ##print self.Max_Signal
        ```
    - `Standard.LibraryLinkBlock` **Function_calcSignalart** -> `BCM Common Library.Function_calcSignalart`
    - `Standard.LibraryLinkBlock` **Function_calcSignalBinarisieren** -> `BCM Common Library.Function_calcSignalBinarisieren`
      - param `Schwellwert` (in=True out=True) = `0.0`
    - `Standard.LibraryLinkBlock` **Function_calcFlankenVorhanden** -> `BCM Common Library.Function_calcFlankenVorhanden`
      - param `Schwellwert` (in=True out=True) = `0.5`
      - param `FlankenVorhanden` (in=True out=True) = `nein`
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
        - param `AnzahlPositiveFlanken` (in=True out=True) = `2`
        - param `AnzahlNegativeFlanken` (in=True out=True) = `2`
        - `Standard.LibraryLinkBlock` **Function_calcAnzahlPositionFlanken** -> `BCM Common Library.Function_calcAnzahlPositionFlanken`
          - param `Schwellwert` (in=True out=True) = `0.5`
          - param `ZeitenNegativeFlanken` (in=True out=True) = `[]`
          - param `AnzahlPositiveFlanken` (in=True out=True) = `0`
          - param `AnzahlNegativeFlanken` (in=True out=True) = `0`
          - param `ZeitenPositiveFlanken` (in=True out=True) = `[]`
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
            - param `Periodenlaenge` (in=True out=True) = `1.0`
            - param `Ergebnis` (in=True out=True) = `0`
            - param `Toleranz` (in=True out=True) = `0.03`
            - param `Pulsdauer` (in=True out=True) = `0.489000000001397`
            - `Standard.LibraryLinkBlock` **Function_calcPeriodenlaenge** -> `BCM Common Library.Function_calcPeriodenlaenge`
              - param `ZeitenPositiveFlanken` (in=True out=True) = `[]`
              - param `ZeitenNegativeFlanken` (in=True out=True) = `[]`
              - param `Periodenlaenge` (in=True out=True) = `0.0`
            - `MainLibrary.Exec` **calcImplusdauer**
              - python:
                ```python
                pFlanken = self.ZeitenPositiveFlanken[:]
                nFlanken = self.ZeitenNegativeFlanken[:]
                Positive_Pulsdauer=0
                Negative_Pulsdauer=0
                Pulsdauer_Low = 0
                Pulsdauer_High = 0
                ##Low_Time = 0
                ##High_Time =0
                ##Toleranz_in_Prozent = 10
                print pFlanken
                print nFlanken
                print self.High_Time
                print self.Low_Time
                
                if len(nFlanken) > len(pFlanken):
                    size = len(nFlanken)
                else:
                    size = len(pFlanken)
                
                Lowtime_List = []
                Hightime_List= []
                
                for i in range(size-1):
                    if pFlanken[0]<nFlanken[0]:
                        Pulsdauer_Low = pFlanken[i+1] - nFlanken[i]
                        Pulsdauer_High = nFlanken[i] - pFlanken[i]
                        Lowtime_List.append(Pulsdauer_Low) # storing Lowtime values in Array
                        Hightime_List.append(Pulsdauer_High) #Storing High time values in Array
                    else:
                        Pulsdauer_Low = nFlanken[i+1] - pFlanken[i]
                        Pulsdauer_High = pFlanken[i] - nFlanken[i]
                        Lowtime_List.append(Pulsdauer_Low) # storing Lowtime values in Array 
                        Hightime_List.append(Pulsdauer_High) #Storing High time values in Array
                
                
                
                #for i in range(size-1):
                    #print pFlanken[i+1]
                    #print nFlanken[i]
                    
                print Lowtime_List
                print Hightime_List
                
                Low_Toleranz = (self.Low_Time/100.0)*self.Toleranz_in_Prozent
                High_Toleranz=(self.High_Time/100.0)*self.Toleranz_in_Prozent
                Reference_Min_Low=self.Low_Time -Low_Toleranz
                Reference_Max_Low=self.Low_Time +Low_Toleranz
                
                print  Reference_Min_Low
                print  Reference_Max_Low
                 
                Reference_Min_High=self.High_Time -High_Toleranz
                Reference_Max_High=self.High_Time +High_Toleranz
                print Reference_Min_High
                print  Reference_Max_High
                
                print Low_Toleranz
                print High_Toleranz
                
                pcount=0
                ncount=0
                
                for j in range(len(Lowtime_List)):
                    if( Lowtime_List[j] >= Reference_Min_Low and  Lowtime_List[j] <=Reference_Max_Low ):
                        print 'positive PASS'
                ##        self.Ergebnis_Low=1
                        pcount=pcount+1
                    else:
                        print 'positive FAIL'
                ##        self.Ergebnis_Low=0
                    
                       
                
                  
                for k in range(len(Hightime_List)):
                    if (Hightime_List[k] >= Reference_Min_High and Hightime_List[k] <=Reference_Max_High):
                        print 'negative PASS'
                ##      self.Ergebnis_High = 1
                        ncount=ncount+1
                    else:
                ##       self.Ergebnis_High = 0
                        print 'negative FAIL'
                   
                
                
                if pcount==len(Lowtime_List):
                    print 'pass'
                    self.Ergebnis_Low = 1
                    ##print   Pulsdauer_High
                    ##print   Pulsdauer_Low
                    ##print  Ergebnis 
                else:
                    self.Ergebnis_Low = 0
                    print 'fail'
                    
                
                if ncount==len(Hightime_List):
                    print 'PASS'
                    self.Ergebnis_High = 1
                else:
                    print 'FAIL'
                    self.Ergebnis_High = 0
                    
                # Final Result 
                if self.Ergebnis_High==1 and self.Ergebnis_Low ==1 and self.Ergebnis_Max==1 and self.Ergebnis_Min==1:
                     self.Ergebnis=1
                     print self.Ergebnis
                else:
                    self.Ergebnis=0
                    print self.Ergebnis
                    
                ```
            - `Standard.LibraryLinkBlock` **Function_set_clsResult** -> `BCM Common Library.Function_set_clsResult`
              - param `cls_Result` (in=True out=True) = `0`
            - `MainLibrary.Serial` **ReportGenerierung**
              - param `Spalten` (in=True out=True) = `[]`
              - param `Daten` (in=True out=True) = `[]`
              - param `Farben` (in=True out=True) = `[]`
              - param `Spalten_1` (in=True out=True) = `[]`
              - param `Daten_1` (in=True out=True) = `[]`
              - param `Farben_1` (in=True out=True) = `[]`
              - param `Spalten_2` (in=True out=True) = `[]`
              - param `Farben_2` (in=True out=True) = `[]`
              - param `Daten_2` (in=True out=True) = `[]`
              - param `Spalten_3` (in=True out=True) = `[]`
              - param `Farben_3` (in=True out=True) = `[]`
              - param `Daten_3` (in=True out=True) = `[]`
              - `MainLibrary.Exec` **ReportText**
                - python:
                  ```python
                  i = 0
                  
                  if Operator_selection==0:
                      print"provide inputs in proper squence"
                      self.Ergebnis=0
                      clsResult=self.Ergebnis
                      self.Farben  = [red]
                      self.Spalten = ['provide inputs in proper squence ']
                  else:
                      #Low time values print
                      self.Spalten = ['Zeit [sec]', 'Signal', 'Reference_Min_Low', 'Reference_Max_Low', 'Pulsdauer_Low [sec]']
                      self.Farben  = [[black, black, black,black,black]]
                      self.Daten = [['%.3f' % (time.time()-SequenceStartTime),self.Signal,Reference_Min_Low,Reference_Max_Low,Pulsdauer_Low]]
                      if self.Ergebnis_Low == 1:
                          self.Farben.append([black,black,black, black,green])
                          print 'Result: Passed'
                          
                      else:
                          self.Farben.append([black, black,black,black,red])
                          print 'Result: Failed'
                          i = i+1
                          #Daten
                      #High time values print
                      self.Spalten_1 = ['Zeit [sec]', 'Signal', 'Reference_Min_High', 'Reference_Max_High', 'Pulsdauer_High [sec]']
                      self.Farben_1  = [[black, black, black,black,black]]
                      self.Daten_1 = [['%.3f' % (time.time()-SequenceStartTime),self.Signal, Reference_Min_High,Reference_Max_High,Pulsdauer_High]]
                      if self.Ergebnis_High == 1:
                          self.Farben_1.append([black,black,black, black,green])
                          print 'Result: Passed'
                          
                      else:
                          self.Farben_1.append([black, black,black,black,red])
                          print 'Result: Failed'
                          i = i+1
                          #Value  at low Time duration :Minimum  Ampltituded level  of signal
                      self.Spalten_2 = ['Zeit [sec]', 'Signal', ' soll Value_Low_Time','Value_Low_Time']
                      self.Farben_2  = [[black, black, black,black]]
                      self.Daten_2 = [['%.3f' % (time.time()-SequenceStartTime),self.Signal,self.Value_Low_Time,self.Min_Signal]]
                      if self.Ergebnis_Min == 1:
                          self.Farben_2.append([black,black,black,green])
                          print 'Result: Passed'
                          
                      else:
                          self.Farben_2.append([black, black,black,red])
                          print 'Result: Failed'
                          i = i+1
                          # Values at Hign Time :Maximum Ampltituded level  of signal
                      self.Spalten_3 = ['Zeit [sec]', 'Signal', 'soll Value_High_Time','Value_High_Time']
                      self.Farben_3  = [[black, black, black,black]]
                      self.Daten_3 = [['%.3f' % (time.time()-SequenceStartTime),self.Signal,self.Value_High_Time,self.Max_Signal]]
                      if self.Ergebnis_Max == 1:
                          self.Farben_3.append([black,black,black,green])
                          print 'Result3: Passed'
                          
                      else:
                          self.Farben_3.append([black, black,black,red])
                          print 'Result3: Failed'
                          i = i+1
                  
                  
                  if clsResult == 1:
                      print 'Final Result: Passed'
                  else:
                      print 'Final Result: Failed'
                  
                      
                          
                  
                  if i == 0:
                      self.Verdict_1 ='Passed'
                  else:
                      self.Verdict_1 = 'Failed'
                  ```
              - `Standard.LibraryLinkBlock` **Function_clsResult_into_Dict** -> `BCM Common Library.Function_clsResult_into_Dict`
                - param `Prefix` (in=True out=True) = `cls_`
                - param `Postfix` (in=True out=True) = `_Konstante`
              - `MainLibrary.Serial` **Funktion_clsResultInDictEintragen** **[DISABLED]**
                - param `Prefix` (in=True out=True) = `cls_`
                - param `Postfix` (in=True out=True) = `_Impuls`
                - `MainLibrary.Serial` **_impl**
                  - `MainLibrary.Exec` **calc**
                    - python:
                      ```python
                      clsVariable = self.Prefix + self.Variablenname + self.Postfix
                      
                      if clsVariable in clsResultDict:
                          if clsResultDict[clsVariable] == 0:
                              pass
                          else:
                              clsResultDict[clsVariable] = clsResult
                      else:
                          clsResultDict.update({clsVariable:clsResult})
                      
                      TestStepResultListe.append(clsResult)
                      
                      del clsVariable
                      ```
              - `Report.AddTable` **AddTable**
              - `Report.AddTable` **AddTable1**
              - `Report.AddTable` **AddTable2**
              - `Report.AddTable` **AddTable3**
              - `MainLibrary.Exec` **del Listen**
                - python:
                  ```python
                  self.Spalten = []
                  self.Farben = []
                  self.Daten = []
                  self.Spalten_1 = []
                  self.Farben_1= []
                  self.Daten_1 = []
                  self.Spalten_2 = []
                  self.Farben_2= []
                  self.Daten_2 = []
                  self.Spalten_3 = []
                  self.Farben_3 = []
                  self.Daten_3 = []
                  ```
            - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
              - attr: State=PrototypeInstance
              - param `Attributes` (in=True out=False) = `{u'NameInReport': u'_AD_.Signal'}`
              - param `Message` (in=True out=False) = `Capture and Evaluation: Blinking_Duration_n_Amplitudes`
          - `Report.AddText` **Berechnung nicht moeglich**
          - `Standard.LibraryLinkBlock` **Function_set_clsResult** -> `BCM Common Library.Function_set_clsResult`
            - param `cls_Result` (in=True out=True) = `0`
          - `Standard.LibraryLinkBlock` **Function_clsResult_into_Dict** -> `BCM Common Library.Function_clsResult_into_Dict`
            - param `Prefix` (in=True out=True) = `cls_`
            - param `Postfix` (in=True out=True) = `_Konstante`
          - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
            - attr: State=PrototypeInstance
            - param `Attributes` (in=True out=False) = `{u'NameInReport': u'_AD_.Signal'}`
            - param `Message` (in=True out=False) = `Capture and Evaluation: Blinking_Duration_n_Amplitudes`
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
        - param `Postfix` (in=True out=True) = `_Konstante`
      - `MetaTemplate.Frame` **AddVerdict1** -> `Test Builder.AddVerdict`
        - attr: State=PrototypeInstance
        - param `Attributes` (in=True out=False) = `{u'NameInReport': u'_AD_.Signal'}`
        - param `Message` (in=True out=False) = `Capture and Evaluation: Blinking_Duration_n_Amplitudes`
    - `MainLibrary.Exec` **del Listen**
      - python:
        ```python
        self.Signal_Werte = [[],[]]
        ```
    - `MainLibrary.Serial` **Print Ende**
      - param `Text` (in=True out=True) = `- 07:05:32 | delta: 529.662 Auswertung Impulsdauer fÃ¼r Signal:  so_sys_ExtrLi_actvFlashLeDshb beendet!`
      - `MainLibrary.Exec` **editText**
        - python:
          ```python
          self.Text = '- %s | delta: %.3f Auswertung Impulsdauer für Signal:  %s beendet!' % (time.strftime('%X'),(time.time()-SequenceStartTime),self.Signal)
          print self.Text
          print '----------------------------------------------------------------------'
          ```
