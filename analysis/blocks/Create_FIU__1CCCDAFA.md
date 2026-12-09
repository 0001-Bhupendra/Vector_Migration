# Create_FIU

Source: `1CCCDAFA-1EA6-4801-A4C7-EA1DF2956522.tbx`

- `MainLibrary.Serial` **Create_FIU**
  - `MainLibrary.Serial` **Serial1**
    - `MainLibrary.ExecFile` **ExecFile**
      - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_FIU_PIN_Config.py`
    - `MainLibrary.Exec` **Get_PIN_Info**
      - python:
        ```python
        #get PIN name
        PIN_name = FIU_PIN_config[self.Pin]
        #print PIN_name
        self.PIN_Name = PIN_name
        
        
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
    - `Standard.LibraryLinkBlock` **EESPort_ActivateError** -> `BCM Common Library.EESPort_ActivateError`
      - param `ErrorCategory` (in=True out=False) = `ShortToGround`
      - param `LoadType` (in=True out=False) = `1`
      - param `PIN` (in=True out=False) = `HORN_REL`
