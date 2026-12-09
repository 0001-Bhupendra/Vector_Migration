# Blinking_Evaluation

Source: `72FE2E02-95C3-453B-AB28-9E477A0B5B9A.tbx`

- `MainLibrary.Serial` **Blinking_Evaluation**
  - param `Min` (in=True out=True) = `0.0`
  - param `Max` (in=True out=True) = `0.0`
  - param `Tolerance` (in=True out=True) = `0`
  - `MainLibrary.Serial` **Serial**
    - param `High_Time_Float` (in=True out=True) = `0.0`
    - param `Low_Time_Float` (in=True out=True) = `0.0`
    - `MainLibrary.ExecFile` **Parameters**
      - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\F175_Parameters.py`
    - `MainLibrary.Exec` **Exec1**
      - python:
        ```python
        self.Low_Time_Float = float(Parameter_Value[self.Param_OFF_time])
        self.High_Time_Float = float(Parameter_Value[self.Param_ON_time])
        
        print self.High_Time_Float
        print self.Low_Time_Float
        ```
    - `Standard.LibraryLinkBlock` **Blinking_Duration_n_Amplitudes** -> `BCM Common Library.Blinking_Duration_n_Amplitudes`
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
