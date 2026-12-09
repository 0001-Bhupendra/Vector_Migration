# BUS_Navigator_Logging START

Source: `DE4FC70A-ADF3-4A39-8CFF-0A88AE8BCCA9.tbx`

- `MainLibrary.Serial` **BUS_Navigator_Logging START**
  - param `Execution_Duration` (in=True out=True) = `400`
  - param `Select_CAN_LIN_BOTH` (in=True out=True) = `BOTH`
  - `MainLibrary.Serial` **LOGGING_BUS_NAVIGATOR**
    - param `ControlDesk_Object` (in=True out=True) = `None`
    - param `Enum_Object` (in=True out=True) = `None`
    - param `ReceiverSystem` (in=True out=True) = `None`
    - `MainLibrary.Exec` **CD_LOGGING_START**
      - python:
        ```python
        from win32com.client import Dispatch
        from dspace.com import Enums
        
        _AD_.File_Path_CAN_Log = _AD_._INFO_.ProjectDirectory + "\CAN_Log_" + _AD_._INFO_.SequenceName+".ASC"
        print _AD_.File_Path_CAN_Log
        
        
        _AD_.File_Path_LIN_Log = _AD_._INFO_.ProjectDirectory + "\LIN_Log_" + _AD_._INFO_.SequenceName+".ASC"
        print _AD_.File_Path_LIN_Log
        
        print _AD_.Execution_Duration
        
        # Create CD Object
        _AD_.ControlDesk_Object = Dispatch('ControlDeskNG.Application.6.2')
        # pop out CD
        _AD_.ControlDesk_Object.MainWindow.Visible = True 
        # Create the enums object.
        _AD_.Enum_Object = Enums(_AD_.ControlDesk_Object)
        # Maximize ControlDesk.
        _AD_.ControlDesk_Object.MainWindow.State = _AD_.Enum_Object.MainWindowState.Maximized
        
        _AD_.ReceiverSystem = _AD_.ControlDesk_Object.BusNavigator.Systems.Item(0)
        ##Take care of the indentation
        
        print _AD_.Enum_Object
        
        if (_AD_.Select_CAN_LIN_BOTH == 'CAN'):
        
            for logger in _AD_.ReceiverSystem.GetAllLoggers(_AD_.Enum_Object.BusType.CAN):
                if logger.State == _AD_.Enum_Object.RunState.Running:
                    logger.Stop()
                logger.Activated = False
                logger.Configuration.LogFileFullPath = _AD_.File_Path_CAN_Log
                logger.Configuration.Duration = _AD_.Execution_Duration
                logger.Configuration.OverwriteMode = False
                logger.Activated = True
                logger.Start()
                
        elif (_AD_.Select_CAN_LIN_BOTH == 'LIN'):
            
            for logger in _AD_.ReceiverSystem.GetAllLoggers(_AD_.Enum_Object.BusType.LIN):
                if logger.State == _AD_.Enum_Object.RunState.Running:
                    logger.Stop()
                logger.Activated = False
                logger.Configuration.LogFileFullPath = _AD_.File_Path_LIN_Log
                logger.Configuration.Duration = _AD_.Execution_Duration
                logger.Configuration.OverwriteMode = True
                logger.Activated = True
                logger.Start()
        
        elif (_AD_.Select_CAN_LIN_BOTH == 'BOTH'):
            
            for logger in _AD_.ReceiverSystem.GetAllLoggers(_AD_.Enum_Object.BusType.CAN):
                if logger.State == _AD_.Enum_Object.RunState.Running:
                    logger.Stop()
                logger.Activated = False
                logger.Configuration.LogFileFullPath = _AD_.File_Path_CAN_Log
                logger.Configuration.Duration = _AD_.Execution_Duration
                logger.Configuration.OverwriteMode = True
                logger.Activated = True
                logger.Start()
        
            for logger in _AD_.ReceiverSystem.GetAllLoggers(_AD_.Enum_Object.BusType.LIN):
                if logger.State == _AD_.Enum_Object.RunState.Running:
                    logger.Stop()
                logger.Activated = False
                logger.Configuration.LogFileFullPath = _AD_.File_Path_LIN_Log
                logger.Configuration.Duration = _AD_.Execution_Duration
                logger.Configuration.OverwriteMode = True
                logger.Activated = True
                logger.Start()
                
        else:
            
            print "None Selected for Logging"
        ```
