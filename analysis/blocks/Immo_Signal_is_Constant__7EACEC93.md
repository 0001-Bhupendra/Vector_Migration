# Immo_Signal_is_Constant

Source: `7EACEC93-CF81-4687-93D3-282B7EAED883.tbx`

- `MainLibrary.Serial` **Immo_Signal_is_Constant**
  - param `GCode_Signal_Path` (in=True out=True) = `()://BusSystems/CAN/C1_CAN/TRM_CODE_RESPONSE/TX/MiniCryptGCode_TRM_Rsp`
  - `MainLibrary.Serial` **Serial**
    - param `Random_Num` (in=True out=True) = `4279309509L`
    - param `F_Code` (in=True out=True) = `1971`
    - param `G_Code` (in=True out=True) = `13169`
    - `MainLibrary.Serial` **RT_ReadVariable**
      - param `VariableName` (in=True out=False) = `so_sys_F231_NBC_BCM_CODE_TRM_REQUEST_MiniCrypt_Rnd_TRM_Rq`
      - param `Value` (in=True out=True) = `0`
      - param `Tolerance` (in=True out=True) = `0.0`
      - param `Tolerance_Calculation` (in=True out=True) = `No`
      - `MainLibrary.Serial` **_impl**
        - param `VariablePath` (in=True out=True) = `()://BusSystems/CAN/C1_CAN/BCM_CODE_TRM_REQUEST/RX/MiniCrypt_Rnd_TRM_Rq`
        - param `Actual_Value` (in=True out=True) = `4279309509L`
        - param `Result` (in=True out=True) = `Failed`
        - param `min_val` (in=True out=True) = `0.0`
        - param `max_val` (in=True out=True) = `0.0`
        - `MainLibrary.Exec` **Get MATLAB model path** **[DISABLED]**
          - python:
            ```python
            # Get the MATLAB variable path
            self.VariablePath = RT_mappings[self.VariableName][0]
            ```
        - `MainLibrary.Exec` **Get MATLAB model path1**
          - python:
            ```python
            # Get the MATLAB variable path
            w = 'self.VariablePath = _AD_.Mapping.LabelMapping.'+self.VariableName+'.Identifier'
            exec (w)
            ```
        - `Standard.LibraryLinkBlock` **Read** -> `XIL API Convenience.Read`
          - param `Value` (in=0 out=1) = `1L`
          - param `OfflineValue` (in=True out=False) = `1L`
        - `MainLibrary.Exec` **Evaluation**
          - python:
            ```python
            if self.Tolerance_Calculation == 'No':
                if self.Value == self.Actual_Value:
                    self.Result='Passed'
                else:
                    self.Result='Failed'
            elif self.Tolerance_Calculation == 'Yes':
                self.min_val = self.Value-self.Tolerance
                self.max_val = self.Value+self.Tolerance
                if self.Actual_Value >= self.min_val and self.Actual_Value <= self.max_val:
                    self.Result='Passed'
                else:
                    self.Result='Failed'
            else:
                pass
            
            #print self.Actual_Value
            
            self.Random_Num = self.Actual_Value
            ```
        - `Report.AddText` **AddText - Read variable** **[DISABLED]**
        - `MainLibrary.Exec` **Write_Classification_to_global_Dict** **[DISABLED]**
          - python:
            ```python
            KlassifikationswerteDict.update({self.VariableName:self.Actual_Value})
            ```
        - `MainLibrary.Serial` **Report_Generation** **[DISABLED]**
          - param `Column` (in=True out=True) = `['Time', 'Variable', 'Expected', 'Actual', 'Result']`
          - param `Color` (in=True out=True) = `[[(0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0)], [(0, 0, 0), (0, 0, 0), (0, 0, 0), (255, 0, 0), (255, 0, 0)]]`
          - param `Data` (in=True out=True) = `[['122.448', u'so_sys_F231_NBC_BCM_CODE_TRM_REQUEST_MiniCrypt_Rnd_TRM_Rq', '0', '4281896359', 'Failed']]`
          - `MainLibrary.Exec` **ReportText**
            - python:
              ```python
              self.Column=[]
              self.Color=[]
              self.Data=[]
              
              if self.Result=='Passed':
                  if self.Tolerance_Calculation == 'No':
                      self.Column = ['Time','Variable','Expected','Actual','Result']
                      self.Color=[[black,black,black,black,black]]
                      self.Data=[['%.3f' % (time.time()-SequenceStartTime),'%s' % self.VariableName,'%s' % self.Value,'%s' % self.Actual_Value,'%s' % self.Result]]
                      self.Color.append([black,black,black,green,green])
                  elif self.Tolerance_Calculation == 'Yes':
                      self.Column = ['Time','Variable','Expected_Min','Expected_Max','Actual','Result']
                      self.Color=[[black,black,black,black,black,black]]
                      self.Data=[['%.3f' % (time.time()-SequenceStartTime),'%s' % self.VariableName,'%s' % self.min_val,'%s' % self.max_val,'%s' % self.Actual_Value,'%s' % self.Result]]
                      self.Color.append([black,black,black,green,green,green])
                  else:
                      pass
              elif self.Result=='Failed':
                  if self.Tolerance_Calculation == 'No':
                      self.Column = ['Time','Variable','Expected','Actual','Result']
                      self.Color=[[black,black,black,black,black]]
                      self.Data=[['%.3f' % (time.time()-SequenceStartTime),'%s' % self.VariableName,'%s' % self.Value,'%s' % self.Actual_Value,'%s' % self.Result]]
                      self.Color.append([black,black,black,red,red])
                  elif self.Tolerance_Calculation == 'Yes':
                      self.Column = ['Time','Variable','Expected_Min','Expected_Max','Actual','Result']
                      self.Color=[[black,black,black,black,black,black]]
                      self.Data=[['%.3f' % (time.time()-SequenceStartTime),'%s' % self.VariableName,'%s' % self.min_val,'%s' % self.max_val,'%s' % self.Actual_Value,'%s' % self.Result]]
                      self.Color.append([black,black,black,red,red,red])
                  else:
                      pass
              else:
                  pass
              #print to output window
              print '- %s | delta: %.3f Classification: %s %.f %.f %s' % (time.strftime('%X'),(time.time()-SequenceStartTime), self.VariableName,self.Value,self.Actual_Value,self.Result)
              ```
          - `Report.AddTable` **AddTable**
          - `MetaTemplate.Frame` **AddVerdict** -> `Test Builder.AddVerdict`
            - attr: State=PrototypeInstance
            - param `Attributes` (in=True out=False) = `{u'NameInReport': u'_AD_.VariableName'}`
            - param `Message` (in=True out=False) = `Read RT Variable`
    - `MainLibrary.Serial` **Conversion**
      - param `Random_Num` (in=True out=True) = `4278199902.0`
      - param `Int` (in=True out=True) = `4279309509L`
      - param `Ran_Number_List` (in=True out=True) = `[255L, 17L, 20L, 197L]`
      - param `F_Code` (in=True out=True) = `1510`
      - param `G_Code` (in=True out=True) = `3092`
      - `MainLibrary.Exec` **Extracting_Bytes_From_Ran_Num**
        - python:
          ```python
          self.Int = int(self.Random_Num)
          print self.Int
          
          print hex(self.Int)
          
          Ran_Num_List = [0,0,0,0]
          Ran_Num_List[0] = (self.Int>>24) & 0xff
          Ran_Num_List[1] = (self.Int>>16) & 0xff
          Ran_Num_List[2] = (self.Int>>8) & 0xff
          Ran_Num_List[3] = self.Int & 0xff
          
          self.Ran_Number_List = Ran_Num_List
          print Ran_Num_List
          
          for x in Ran_Num_List:
              print hex(x)
          ```
      - `MainLibrary.Exec` **Exec**
        - python:
          ```python
          shift_register_u32 = 0
          shift_register_u8 = [0, 0, 0, 0]
          index = 0
          tab_index = 0
          bitmask = 0
          counter = 0
          secretkey_h = 0
          f_result = 0
          g_result = 0
          FCodeResult = 0
          GCodeResult = 0
          wfsFoneOne = 0
          wfsFoneTwo = 0
          wfsGoneOne = 0
          wfsGoneTwo = 0
          
          MC = [0x00,0x01,0x02,0x03,0x04,0x05,0x06,0x07,0x08,0x09,0x0A,0X0B,0X0C,0X0D,0X0E,0X0F]
          BIT15 = 0x8000
          CUSTOMER_KEY_L = 0x0e080004
          CUSTOMER_KEY_H =  0x0011
          START_DIVERGENCY = 0x26 # 38
          F_SIZE = 0xC # 12
          GAP_DIVERGENCY = 0x14 # 20
          G_SIZE = 0xE #14
          HH_MASKE = 0x84
          HL_MASKE = 0x28
          LH_MASKE = 0x50
          LL_MASKE = 0x03
          F_MASK = 0x0FFF
          G_MASK = 0x3FFF
          bitmask_tab = [0x80,0x40,0x20,0x10,0x08,0x04,0x02,0x01]
          wfsMK = [0x00, 0x00, 0x00, 0x00, 0x00, 0x00]
          wfsMK[0] = MC[6]
          wfsMK[1] = MC[7]
          wfsMK[2] = MC[8]
          wfsMK[3] = MC[3]
          wfsMK[4] = MC[4]
          wfsMK[5] = MC[5]   
          wfsRandom = self.Ran_Number_List # Values from BCM
          output_tab = [0xd7,0x74,0x24,0x91,0x83,0x65,0xbc,0x4d,0xe3,0x55,0x38,0xfb,0x76,0x2c,0x8d,0x70,0xf5,0x23,0x85,0xe5,0x8c,0x1c,0xfc,0x6e,0xa7,0x22,0xb9,0x33,0x39,0x7c,0x48,0x0a]
          feedback_tab = [0x66,0x66,0x66,0x66,0x99,0x99,0x99,0x99,0x66,0x66,0x66,0x66,0x99,0x99,0x99,0x99,0x99,0x99,0x99,0x99,0x66,0x66,0x66,0x66,0x99,0x99,0x99,0x99,0x66,0x66,0x66,0x66]
          
          shift_register_u8[0] = wfsRandom[3] ^ wfsMK[3]
          shift_register_u8[1] = wfsRandom[2] ^ wfsMK[2]
          shift_register_u8[2] = wfsRandom[1] ^ wfsMK[1]
          shift_register_u8[3] = wfsRandom[0] ^ wfsMK[0]
          
          shift_register_u32 = (shift_register_u8[0] << 24)|(shift_register_u8[1] << 16)|(shift_register_u8[2] << 8)|(shift_register_u8[3])
          
          shift_register_u32 = shift_register_u32 ^ CUSTOMER_KEY_L
          
          shift_register_u8[0] = (shift_register_u32 >> 24) & 0xFF
          shift_register_u8[1] = (shift_register_u32 >> 16) & 0xFF
          shift_register_u8[2] = (shift_register_u32 >> 8) & 0xFF
          shift_register_u8[3] = (shift_register_u32) & 0xFF 
          
          secretkey_h = (wfsMK[4]) + ((wfsMK[5]) << 8)
          secretkey_h = secretkey_h ^ CUSTOMER_KEY_H
          secretkey_h = secretkey_h << 2
          
          counter = START_DIVERGENCY + F_SIZE + GAP_DIVERGENCY + G_SIZE 
          #counter = 1
          
          #loop
          for x in range (counter):
              index = (shift_register_u8[0] & HH_MASKE)
              index = index |(shift_register_u8[1] & HL_MASKE)
              index = index |(shift_register_u8[2] & LH_MASKE)
              index = index |(shift_register_u8[3] & LL_MASKE)
          
              tab_index = index >> 3
              
              bitmask = bitmask_tab[index & 0x07]
              
              shift_register_u32 = (shift_register_u8[0] << 24)|(shift_register_u8[1] << 16)|(shift_register_u8[2] << 8)|(shift_register_u8[3])
              
              shift_register_u32 = shift_register_u32 << 1
          
              shift_register_u8[0] = (shift_register_u32 >> 24) & 0xFF
              shift_register_u8[1] = (shift_register_u32 >> 16) & 0xFF
              shift_register_u8[2] = (shift_register_u32 >> 8) & 0xFF
              shift_register_u8[3] = (shift_register_u32) & 0xFF
          
              if ((feedback_tab[tab_index] & bitmask) != 0):
                  shift_register_u8[3] = shift_register_u8[3]|1
              if (counter <= G_SIZE):
                  g_result = g_result << 1
                  if ((output_tab[tab_index] & bitmask) != 0):
                      g_result = g_result|1
              else:
                  if (counter <= GAP_DIVERGENCY + G_SIZE):
                      if (secretkey_h & BIT15):
                          shift_register_u8[3] = shift_register_u8[3] ^ 1
                      secretkey_h = secretkey_h << 1
                  else:
                      if (counter <= F_SIZE + GAP_DIVERGENCY + G_SIZE):
                          f_result = f_result << 1
                          if ((output_tab[tab_index] & bitmask) != 0):
                              f_result = f_result|1
              counter = counter-1
          
          f_result = f_result & F_MASK
          g_result = g_result & G_MASK
          
          print "GCode hex value is " + hex(f_result) 
          print "GCode hex value is " + hex(g_result)
          
          print "GCode hex value is " + str(f_result)
          print "GCode hex value is " + str(g_result)
          
          
          self.F_Code = f_result
          self.G_Code = g_result
          
          
          
          ```
    - `Standard.LibraryLinkBlock` **Write** -> `XIL API Convenience.Write`
      - param `Variable` (in=True out=False) = `()://BusSystems/CAN/C1_CAN/TRM_CODE_RESPONSE/TX/MiniCryptGCode_TRM_Rsp`
      - param `Value` (in=True out=False) = `None`
    - `Standard.LibraryLinkBlock` **RT_ReadVariable1** -> `BCM Common Library.RT_ReadVariable`
      - param `Value` (in=True out=True) = `0`
      - param `Tolerance` (in=True out=True) = `0.0`
      - param `Tolerance_Calculation` (in=True out=True) = `No`
