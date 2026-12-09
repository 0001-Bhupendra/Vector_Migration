# BUS_Navigator_Logging STOP

Source: `9CAC5CD6-868C-41D4-8316-52288B56B89C.tbx`

- `MainLibrary.Serial` **BUS_Navigator_Logging STOP**
  - `MainLibrary.Serial` **LOGGING_BUS_NAVIGATOR**
    - param `ControlDesk_Object` (in=True out=True) = `None`
    - param `Enum_Object` (in=True out=True) = `None`
    - param `ReceiverSystem` (in=True out=True) = `None`
    - `MainLibrary.Exec` **CD_LOGGING_STOP**
      - python:
        ```python
        from win32com.client import Dispatch
        from dspace.com import Enums
        
        # Create CD Object
        _AD_.ControlDesk_Object = Dispatch('ControlDeskNG.Application.6.2')
        # pop out CD
        #_AD_.ControlDesk_Object.MainWindow.Visible = True 
        # Create the enums object.
        _AD_.Enum_Object = Enums(_AD_.ControlDesk_Object)
        # Maximize ControlDesk.
        #_AD_.ControlDesk_Object.MainWindow.State = _AD_.Enum_Object.MainWindowState.Maximized
        
        _AD_.ReceiverSystem = _AD_.ControlDesk_Object.BusNavigator.Systems.Item(0)
        #Take care of the indentation
        for logger in _AD_.ReceiverSystem.GetAllLoggers(_AD_.Enum_Object.BusType.CAN):
            if logger.State == _AD_.Enum_Object.RunState.Running:
                logger.Stop()
            logger.Activated = False
            
        for logger in _AD_.ReceiverSystem.GetAllLoggers(_AD_.Enum_Object.BusType.LIN):
            if logger.State == _AD_.Enum_Object.RunState.Running:
                logger.Stop()
            logger.Activated = False
        ##    logger.Configuration.LogFileFullPath ='D:\Dilip\BUS_NAVIGATOR_LOGGING\BUS_NAVIGATOR_LOGGING.ASC'
        ##    logger.Configuration.Duration = 10.0
        ##    logger.Configuration.OverwriteMode = True
        ##    logger.Activated = True
        ##    logger.Start()
            
        ```
