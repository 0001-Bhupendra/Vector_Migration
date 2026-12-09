# DeInit_Sequence

Source: `72D5EACE-F019-4CA0-A2A3-AEA53DE50A39.tbx`

- `MainLibrary.Serial` **DeInit_Sequence**
  - `MainLibrary.Serial` **Impl**
    - `MainLibrary.Exec` **StartMsg**
      - python:
        ```python
        print ""
        print ""
        print "########################################################"
        print "# ...........De-Initialization Started.................."
        print "########################################################"
        print ""
        print ""
        
        ```
    - `MetaTemplate.Frame` **Impl** -> `Test Builder.Step`
      - attr: State=PrototypeInstance
      - param `Attributes` (in=True out=False) = `{}`
      - `MetaTemplate.ActualBlockSlot` **Body**
        - `Standard.LibraryLinkBlock` **Sti_KL30_Reset** -> `Project_Lib_BEG.Sti_KL30_Reset` **[DISABLED]**
        - `MainLibrary.Serial` **MAPort**
          - `Standard.LibraryLinkBlock` **InitMAPort** -> `XIL API Convenience.InitMAPort`
            - param `MAPortConfiguration` (in=True out=False) = `{u'ApplicationPath': u'', u'PlatformIdentifier': u''}`
            - param `Vendor` (in=True out=False) = `dSPACE`
          - `Report.AddText` **MAPort Initalization**
          - `MainLibrary.Exec` **MAPort**
            - python:
              ```python
              print "Releasing MAPort..."
              ```
          - `Standard.LibraryLinkBlock` **ReleaseMAPort** -> `XIL API Convenience.ReleaseMAPort`
          - `MainLibrary.Exec` **MAPort1**
            - python:
              ```python
              print "MAPort Released"
              ```
        - `Report.AddText` **ESSPort Initalization** **[DISABLED]**
        - `Standard.LibraryLinkBlock` **EESPort_Release** -> `BCM Common Library.EESPort_Release` **[DISABLED]**
        - `MainLibrary.Exec` **OutputFenster**
          - python:
            ```python
            print ""
            print ""
            print "########################################################"
            print "# De-Initialization Complete..."
            print "########################################################"
            print ""
            print ""
            
            ```
