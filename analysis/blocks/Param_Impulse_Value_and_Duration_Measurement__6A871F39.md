# Param_Impulse_Value_and_Duration_Measurement

Source: `6A871F39-1585-45FA-BDD4-E261879694C9.tbx`

- `MainLibrary.Serial` **Param_Impulse_Value_and_Duration_Measurement**
  - param `Min_Value` (in=True out=True) = `0.0`
  - param `Max_Value` (in=True out=True) = `0.0`
  - param `Tolerance` (in=True out=True) = `0.0`
  - param `Int_Start` (in=True out=True) = `0`
  - param `Int_Stop` (in=True out=True) = `0`
  - `MainLibrary.Serial` **Serial**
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
    - `Standard.LibraryLinkBlock` **Impulse_Value_and_Duration_Measurement** -> `BCM Common Library.Impulse_Value_and_Duration_Measurement`
      - param `Signal` (in=True out=True) = `HiL_In_DWA_Horn`
      - param `Pulsdauer_Soll` (in=True out=True) = `50`
      - param `Toleranz` (in=True out=True) = `0.0`
      - param `Intervall_Start` (in=True out=True) = `0`
      - param `Intervall_Stop` (in=True out=True) = `30000`
      - param `ReportType` (in=True out=True) = `Plot einfügen`
      - param `Schwellwert` (in=True out=True) = `0`
      - param `Min_Value` (in=True out=True) = `0.0`
      - param `Min_Value_Tolerance` (in=True out=True) = `0.0`
      - param `Max_Value` (in=True out=True) = `0.0`
      - param `Max_Value_Tolerance` (in=True out=True) = `0.0`
