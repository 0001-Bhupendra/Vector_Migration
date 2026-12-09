# Impulse_Signal

Source: `1EC25864-7660-4500-80CF-6C120CCBFD62.tbx`

- `MainLibrary.Serial` **Impulse_Signal**
  - param `Time` (in=True out=True) = `0.5`
  - param `Min_Value` (in=True out=True) = `0.0`
  - param `Max_Value` (in=True out=True) = `1.0`
  - `MainLibrary.Serial` **Serial**
    - `Standard.LibraryLinkBlock` **RT_WriteVariable** -> `BCM Common Library.RT_WriteVariable`
      - param `VariableName` (in=True out=False) = `si_LIN_SMLSs_01__BH_Blinker_li_LIN6`
      - param `Value` (in=True out=True) = `0`
    - `Standard.LibraryLinkBlock` **RT_WriteVariable1** -> `BCM Common Library.RT_WriteVariable`
      - param `VariableName` (in=True out=False) = `si_LIN_SMLSs_01__BH_Blinker_li_LIN6`
      - param `Value` (in=True out=True) = `1`
    - `Standard.LibraryLinkBlock` **Wait** -> `BCM Common Library.Wait`
      - param `Time` (in=True out=True) = `0.0`
    - `Standard.LibraryLinkBlock` **RT_WriteVariable2** -> `BCM Common Library.RT_WriteVariable`
      - param `VariableName` (in=True out=False) = `si_LIN_SMLSs_01__BH_Blinker_li_LIN6`
      - param `Value` (in=True out=True) = `0`
