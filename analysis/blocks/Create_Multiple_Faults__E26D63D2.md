# Create_Multiple_Faults

Source: `E26D63D2-4775-4E50-822C-61A07F2A38B6.tbx`

- `MainLibrary.Serial` **Create_Multiple_Faults**
  - condition: `len(self.PIN_Numbers)==1`
  - param `PIN_Numbers` (in=True out=True) = `[]`
  - `MainLibrary.Serial` **Serial1**
    - condition: `len(self.PIN_Numbers)==1`
    - param `PIN_Names` (in=True out=True) = `[]`
    - param `Load_Types` (in=True out=True) = `[]`
    - `MainLibrary.ExecFile` **ExecFile**
      - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_FIU_PIN_Config.py`
    - `MainLibrary.Exec` **Get_PIN_Info**
      - python:
        ```python
        self.PIN_Names=[]
        self.Load_Types=[]
        #get PIN name
        for x in range(len(self.PIN_Numbers)):
            PIN_name = FIU_PIN_config[self.PIN_Numbers[x]]
            self.PIN_Names.append(PIN_name)
            self.Load_Types.append(0)
        
        
        #select error type
        
        if self.Fault_type == 'SCG' :
            self.Error_Catergory = 'ShortToGround'
        elif self.Fault_type == 'SCUB':
            self.Error_Catergory = 'ShortToUbatt'
        else :
            self.Error_Catergory = 'Interrupt'
            
        
        #print self.Error_Catergory
                
        ```
    - `Standard.LibraryLinkBlock` **EESPort_Init** -> `BCM Common Library.EESPort_Init`
    - `MainLibrary.IfThenElse` **IfThenElse**
      - condition: `len(self.PIN_Numbers)==1`
      - condition: `len(self.PIN_Numbers)==1`
      - condition: `len(self.PIN_Numbers)==1`
      - `MainLibrary.Exec` **Exec**
        - python:
          ```python
          self.PIN_Name=self.PIN_Names[0]
          ```
      - `Standard.LibraryLinkBlock` **EESPort_ActivateError** -> `BCM Common Library.EESPort_ActivateError`
        - param `ErrorCategory` (in=True out=False) = `ShortToUbatt`
        - param `LoadType` (in=True out=False) = `0`
        - param `PIN` (in=True out=False) = `ABL_L`
      - `Standard.LibraryLinkBlock` **EESPort_Activate_MultiPinError** -> `BCM Common Library.EESPort_Activate_MultiPinError`
        - param `ErrorCategory` (in=True out=False) = `Interrupt`
        - param `PIN_Names` (in=True out=False) = `[u'', u'']`
        - param `LoadTypes` (in=True out=False) = `[0, 0]`
