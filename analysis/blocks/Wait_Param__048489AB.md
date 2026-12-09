# Wait_Param

Source: `048489AB-6B77-4547-B595-34F4622C9B76.tbx`

- `MainLibrary.Serial` **Wait_Param**
  - `MainLibrary.Serial` **Serial**
    - param `Param_Time` (in=True out=True) = `0.0`
    - `MainLibrary.ExecFile` **Parameters**
      - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_Parameters.py`
    - `MainLibrary.Exec` **Exec1**
      - python:
        ```python
        y = self.Parameter
        #print y
        config = Parameter_Value[y]
        #print config
        
        self.Param_Time = float(config)
        ```
    - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
      - param `Time` (in=True out=True) = `0.0`
