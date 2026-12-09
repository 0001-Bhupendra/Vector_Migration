# ClearDTCs_and_Check_for_NoErrors

Source: `00AB2084-B7EE-4914-96DB-79EEB11C078B.tbx`

- `MainLibrary.Serial` **ClearDTCs_and_Check_for_NoErrors**
  - `MainLibrary.Serial` **_impl**
    - `Standard.LibraryLinkBlock` **Diag_ClearAllDTCs** -> `BCM Common Library.Diag_ClearAllDTCs`
    - `Standard.LibraryLinkBlock` **Diag_ReadDTCs** -> `BCM Common Library.Diag_ReadDTCs`
      - param `DTCs` (in=True out=False) = `{}`
