      
Measure_Value_Config = { 

#Diag Measured Values
"External_Mirror_Position"      : { "DID" : [ '26' , '51' ] , "Byte_Or_Bit" : "Byte" , "Start_Byte" : "0" , "Stop_Byte" : "0", "Start_Bit" : "0" , "Stop_Bit" : "3"} ,
"CeilingLightsInputs"           : { "DID" : [ '01' , '39' ] , "Byte_Or_Bit" : "Byte" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "0" , "Stop_Bit" : "7"} ,
"Engine_Status"                 : { "DID" : [ '19' , '1E' ] , "Byte_Or_Bit" : "Byte" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "0" , "Stop_Bit" : "3"} ,
"External_Mirror_Input"         : { "DID" : [ '26' , '50' ] , "Byte_Or_Bit" : "Byte" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "0" , "Stop_Bit" : "3"} ,
#"External_Mirror_Control"       : { "DID" : [ '26' , '52' ] , "Byte_Or_Bit" : "Byte" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "0" , "Stop_Bit" : "7"} ,
"RechargeSts"                   : { "DID" : [ '01' , '47' ] , "Byte_Or_Bit" : "Byte" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "0" , "Stop_Bit" : "7"} ,
"EngineSpeed"                   : { "DID" : [ '01' , '47' ] , "Byte_Or_Bit" : "Byte" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "0" , "Stop_Bit" : "7"} ,

#0x2650
"External_Mirror_Input_Mirror_Selected"      : { "DID" : [ '26' , '50' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "0" , "Stop_Bit" : "1"} ,
"External_Mirror_Input_Mirror_Movement_Direction"      : { "DID" : [ '26' , '50' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" , "Stop_Byte" : "1" , "Start_Bit" : "0" , "Stop_Bit" : "3"} ,

#0x2651
"External_Mirror_Left_Hori_Pos"      : { "DID" : [ '26' , '51' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "0" , "Stop_Bit" : "7"} ,
"External_Mirror_Left_Vert_Pos"      : { "DID" : [ '26' , '51' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" , "Stop_Byte" : "1" , "Start_Bit" : "0" , "Stop_Bit" : "7"} ,
"External_Mirror_Right_Hori_Pos"      : { "DID" : [ '26' , '51' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "2" , "Stop_Byte" : "2" , "Start_Bit" : "0" , "Stop_Bit" : "7"} ,
"External_Mirror_Right_Vert_Pos"      : { "DID" : [ '26' , '51' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "3" , "Stop_Byte" : "3" , "Start_Bit" : "0" , "Stop_Bit" : "7"} ,

#0x2652
"External_Mirror_Control_Mirror_Selected"      : { "DID" : [ '26' , '52' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "0" , "Stop_Bit" : "1"} ,
"External_Mirror_Control_Mirror_Movement_Direction"      : { "DID" : [ '26' , '52' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "2" , "Stop_Bit" : "5"} ,
"External_Mirror_Control_Mirror_Fold_Command"      : { "DID" : [ '26' , '52' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "6" , "Stop_Bit" : "7"} ,


#0x2800
"TimeAndDate_Hour1"             : { "DID" : [ '28' , '00' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "0" , "Stop_Bit" : "3"} ,
"TimeAndDate_Hour2"             : { "DID" : [ '28' , '00' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "4" , "Stop_Bit" : "7"} ,
"TimeAndDate_Minute1"           : { "DID" : [ '28' , '00' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" , "Stop_Byte" : "1" , "Start_Bit" : "0" , "Stop_Bit" : "3"} ,
"TimeAndDate_Minute2"           : { "DID" : [ '28' , '00' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" , "Stop_Byte" : "1" , "Start_Bit" : "4" , "Stop_Bit" : "7"} ,
"TimeAndDate_Day1"              : { "DID" : [ '28' , '00' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "2" , "Stop_Byte" : "2" , "Start_Bit" : "0" , "Stop_Bit" : "3"} ,
"TimeAndDate_Day2"              : { "DID" : [ '28' , '00' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "2" , "Stop_Byte" : "2" , "Start_Bit" : "4" , "Stop_Bit" : "7"} ,
"TimeAndDate_Month1"            : { "DID" : [ '28' , '00' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "3" , "Stop_Byte" : "3" , "Start_Bit" : "0" , "Stop_Bit" : "3"} ,
"TimeAndDate_Month2"            : { "DID" : [ '28' , '00' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "3" , "Stop_Byte" : "3" , "Start_Bit" : "4" , "Stop_Bit" : "7"} ,
"TimeAndDate_Year1"             : { "DID" : [ '28' , '00' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "4" , "Stop_Byte" : "4" , "Start_Bit" : "0" , "Stop_Bit" : "3"} ,
"TimeAndDate_Year2"             : { "DID" : [ '28' , '00' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "4" , "Stop_Byte" : "4" , "Start_Bit" : "4" , "Stop_Bit" : "7"} ,
"TimeAndDate_Year3"             : { "DID" : [ '28' , '00' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "5" , "Stop_Byte" : "5" , "Start_Bit" : "0" , "Stop_Bit" : "3"} ,
"TimeAndDate_Year4"             : { "DID" : [ '28' , '00' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "5" , "Stop_Byte" : "5" , "Start_Bit" : "4" , "Stop_Bit" : "7"} ,
#0x40A6
"C1CAN_STATUS_B_CAN_PowerModeSts"      : { "DID" : [ '40' , 'A6' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "0" , "Stop_Bit" : "1"} ,
"BHCAN_STATUS_NCL_PowerModeSts"        : { "DID" : [ '40' , 'A6' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "3" , "Stop_Bit" : "4"} ,
"BHCAN_STATUS_NPP_PowerModeSts"        : { "DID" : [ '40' , 'A6' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "6" , "Stop_Bit" : "7"} ,
"BHCAN_STATUS_NQS_PowerModeSts"        : { "DID" : [ '40' , 'A6' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" , "Stop_Byte" : "1" , "Start_Bit" : "0" , "Stop_Bit" : "1"} ,
"BHCAN_STATUS_NAG_PowerModeSts"        : { "DID" : [ '40' , 'A6' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" , "Stop_Byte" : "1" , "Start_Bit" : "3" , "Stop_Bit" : "4"} ,
"BHCAN_STATUS_NAP_PowerModeSts"        : { "DID" : [ '40' , 'A6' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" , "Stop_Byte" : "1" , "Start_Bit" : "6" , "Stop_Bit" : "7"} ,
"C1CAN_RFHUB2_PowerModeSts_NPE "       : { "DID" : [ '40' , 'A6' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "2" , "Stop_Byte" : "2" , "Start_Bit" : "0" , "Stop_Bit" : "1"} ,
"BHCAN_STATUS_NPG_PowerModeSts"        : { "DID" : [ '40' , 'A6' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "2" , "Stop_Byte" : "2" , "Start_Bit" : "3" , "Stop_Bit" : "4"} ,
"C2CAN_STATUS_C_ADC_ADC_PowerModeSts"  : { "DID" : [ '40' , 'A6' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "2" , "Stop_Byte" : "2" , "Start_Bit" : "6" , "Stop_Bit" : "7"} ,
"C2CAN_STATUS_C_ASM_ASM_PowerModeSts"  : { "DID" : [ '40' , 'A6' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "3" , "Stop_Byte" : "3" , "Start_Bit" : "0" , "Stop_Bit" : "1"} ,
"BHCAN_STATUS_ELL_STS_LH_PowerModeSts" : { "DID" : [ '40' , 'A6' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "3" , "Stop_Byte" : "3" , "Start_Bit" : "3" , "Stop_Bit" : "4"} ,
"BHCAN_STATUS_ELR_STS_RH_PowerModeSts" : { "DID" : [ '40' , 'A6' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "3" , "Stop_Byte" : "3" , "Start_Bit" : "6" , "Stop_Bit" : "7"} ,
"BHCAN_STATUS_ERL_STS_LV_PowerModeSts" : { "DID" : [ '40' , 'A6' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "4" , "Stop_Byte" : "4" , "Start_Bit" : "0" , "Stop_Bit" : "1"} ,
"BHCAN_STATUS_ERR_STS_RV_PowerModeSts" : { "DID" : [ '40' , 'A6' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "4" , "Stop_Byte" : "4" , "Start_Bit" : "3" , "Stop_Bit" : "4"} ,
"BHCAN_STATUS_NIT_PowerModeSts"        : { "DID" : [ '40' , 'A6' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "4" , "Stop_Byte" : "4" , "Start_Bit" : "6" , "Stop_Bit" : "7"} ,

#F002
"ADCFuelLevel"           : { "DID" : [ '01' , '3B' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" , "Stop_Byte" : "1" , "Start_Bit" : "0" , "Stop_Bit" : "7"} ,
"FuelLevel"              : { "DID" : [ '01' , '66' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" , "Stop_Byte" : "1" , "Start_Bit" : "0" , "Stop_Bit" : "7"} ,
"ExternalTemperature"    : { "DID" : [ '01' , '03' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" , "Stop_Byte" : "1" , "Start_Bit" : "0" , "Stop_Bit" : "7"} ,

#F008
"SBMT"                          : { "DID" : [ '01' , '52' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "2" , "Stop_Bit" : "2"} ,
"BatteryVoltage"                : { "DID" : [ '10' , '04' ] , "Byte_Or_Bit" : "Byte" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "0" , "Stop_Bit" : "7"} ,
"ADCBatteryVoltage"             : { "DID" : [ '12' , '04' ] , "Byte_Or_Bit" : "Byte" , "Start_Byte" : "0" , "Stop_Byte" : "1" , "Start_Bit" : "0" , "Stop_Bit" : "7"} ,

#F023
"Odometer"                      : { "DID" : [ '20' , '01' ] , "Byte_Or_Bit" : "Byte" , "Start_Byte" : "0" , "Stop_Byte" : "2" , "Start_Bit" : "0" , "Stop_Bit" : "7"} ,
"OdometerValue_LastFlash"       : { "DID" : [ '20' , '02' ] , "Byte_Or_Bit" : "Byte" , "Start_Byte" : "0" , "Stop_Byte" : "2" , "Start_Bit" : "0" , "Stop_Bit" : "7"} ,

#F030
"LicensePlateLight"             : { "DID" : [ '01' , '50' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "2" , "Stop_Byte" : "2" , "Start_Bit" : "1" , "Stop_Bit" : "1"} ,

#F033
"0x0133_RearFogCmd"             : { "DID" : [ '01' , '33' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" , "Stop_Byte" : "1" , "Start_Bit" : "3" , "Stop_Bit" : "3"} ,
"0x0150_RearFogCmd"             : { "DID" : [ '01' , '50' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "2" , "Stop_Byte" : "2" , "Start_Bit" : "0" , "Stop_Bit" : "0"} ,

#F040
"VehSts_KeyON"                  : { "DID" : [ '01' , '31' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "2" , "Stop_Bit" : "2"} ,
"VehSts_KeyCrankON"             : { "DID" : [ '01' , '31' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "3" , "Stop_Bit" : "3"} ,
"IgnitionStatus"                : { "DID" : [ '19' , '21' ] , "Byte_Or_Bit" : "Byte" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "0" , "Stop_Bit" : "7"} ,

#F056
"VehSts_BreakLightSwitchSts"    : { "DID" : [ '01' , '31' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" , "Stop_Byte" : "1" , "Start_Bit" : "6" , "Stop_Bit" : "6"} ,
"Brakes_BreakLightSwitchSts"    : { "DID" : [ '01' , '32' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "2" , "Stop_Bit" : "2"} ,

#F057
"ExternalRearLeftStopLight"     : { "DID" : [ '01' , '50' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "2" , "Stop_Byte" : "2" , "Start_Bit" : "3" , "Stop_Bit" : "3"} ,
"ExternalRearRightStopLight"    : { "DID" : [ '01' , '50' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "2" , "Stop_Byte" : "2" , "Start_Bit" : "4" , "Stop_Bit" : "4"} ,
"InternalRearLeftStopLight"     : { "DID" : [ '01' , '50' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" , "Stop_Byte" : "1" , "Start_Bit" : "4" , "Stop_Bit" : "4"} ,
"InternalRearRightStopLight"    : { "DID" : [ '01' , '50' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "2" , "Stop_Byte" : "2" , "Start_Bit" : "5" , "Stop_Bit" : "5"} ,

#F061
"VehSts_ReverseGearSts"         : { "DID" : [ '01' , '31' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "6" , "Stop_Bit" : "6"} ,

#F091
"DriverDoorSts"                 : { "DID" : [ '01' , '30' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" , "Stop_Byte" : "1" , "Start_Bit" : "0" , "Stop_Bit" : "1"} ,
"PsngrDoorSts"                  : { "DID" : [ '01' , '30' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" , "Stop_Byte" : "1" , "Start_Bit" : "2" , "Stop_Bit" : "3"} ,
"RearLeftDoorSts"               : { "DID" : [ '01' , '30' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" , "Stop_Byte" : "1" , "Start_Bit" : "4" , "Stop_Bit" : "5"} ,
"RearRightDoorSts"              : { "DID" : [ '01' , '30' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" , "Stop_Byte" : "1" , "Start_Bit" : "6" , "Stop_Bit" : "7"} ,

#F104
"Windows_Lifter_Position_Left"       :  { "DID" : [ '26' , '40' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" ,  "Stop_Byte" : "0" , "Start_Bit" : "0" ,   "Stop_Bit" : "3"} ,
"Windows_Lifter_Position_Right"      :  { "DID" : [ '26' , '40' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" ,  "Stop_Byte" : "1" , "Start_Bit" : "0" ,   "Stop_Bit" : "3"} ,
"Assembly_Mode_Sts_Left"             :  { "DID" : [ '26' , '40' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" ,  "Stop_Byte" : "0" , "Start_Bit" : "4" ,   "Stop_Bit" : "4"} ,
"Assembly_Mode_Sts_Right"            :  { "DID" : [ '26' , '40' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" ,  "Stop_Byte" : "1" , "Start_Bit" : "4" ,   "Stop_Bit" : "4"} ,
"Vehicle_speed"                      :  { "DID" : [ '10' , '02' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" ,  "Stop_Byte" : "1" , "Start_Bit" : "0" ,   "Stop_Bit" : "7"} ,
"DriverFrontWindowUp"                :  { "DID" : [ '01' , '38' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" ,  "Stop_Byte" : "0" , "Start_Bit" : "0" ,   "Stop_Bit" : "0"} ,
"DriverFrontWindowDown"              :  { "DID" : [ '01' , '38' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" ,  "Stop_Byte" : "0" , "Start_Bit" : "1" ,   "Stop_Bit" : "1"} ,
"PassengerFrontWindowUp"             :  { "DID" : [ '01' , '38' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" ,  "Stop_Byte" : "0" , "Start_Bit" : "6" ,   "Stop_Bit" : "6"} ,
"PassengerFrontWindowDown"           :  { "DID" : [ '01' , '38' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" ,  "Stop_Byte" : "0" , "Start_Bit" : "7" ,   "Stop_Bit" : "7"} ,
"FrontSideRearLeftWindowUp"          :  { "DID" : [ '01' , '38' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" ,  "Stop_Byte" : "0" , "Start_Bit" : "2" ,   "Stop_Bit" : "2"} ,
"FrontSideRearLeftWindowDown"        :  { "DID" : [ '01' , '38' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" ,  "Stop_Byte" : "0" , "Start_Bit" : "3" ,   "Stop_Bit" : "3"} ,
"FrontSideRearRightWindowUp"         :  { "DID" : [ '01' , '38' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" ,  "Stop_Byte" : "0" , "Start_Bit" : "4" ,   "Stop_Bit" : "4"} ,
"FrontSideRearRightWindowDown"       :  { "DID" : [ '01' , '38' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" ,  "Stop_Byte" : "0" , "Start_Bit" : "5" ,   "Stop_Bit" : "5"} ,
"RearSideRearLeftWindowUp"           :  { "DID" : [ '01' , '38' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" ,  "Stop_Byte" : "1" , "Start_Bit" : "0" ,   "Stop_Bit" : "0"} ,
"RearSideRearLeftWindowDown"         :  { "DID" : [ '01' , '38' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" ,  "Stop_Byte" : "1" , "Start_Bit" : "1" ,   "Stop_Bit" : "1"} ,
"RearSideRearRightWindowUp"          :  { "DID" : [ '01' , '38' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" ,  "Stop_Byte" : "1" , "Start_Bit" : "2" ,   "Stop_Bit" : "2"} ,
"RearSideRearRightWindowDown"        :  { "DID" : [ '01' , '38' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" ,  "Stop_Byte" : "1" , "Start_Bit" : "3" ,   "Stop_Bit" : "3"} ,

#F301
"Front_Bonnet_Switch_B34"                          : { "DID" : [ '01' , '30' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "0" , "Stop_Bit" : "0"} ,
"Front_Bonnet_Redundant_Switch_A31"                : { "DID" : [ '01' , '30' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "1" , "Stop_Bit" : "1"} ,
"Int_Trunk_Open_Button_A53"                        : { "DID" : [ '01' , '30' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "3" , "Stop_Bit" : "3"} ,
"Ext_Trunk_Open_Button_B14"                        : { "DID" : [ '01' , '30' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "4" , "Stop_Bit" : "4"} ,
"SA_Switch_A24"                                    : { "DID" : [ '01' , '30' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "5" , "Stop_Bit" : "5"} ,
"DF_Switch_C41"                                    : { "DID" : [ '01' , '30' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "6" , "Stop_Bit" : "6"} ,
"SK_Switch_A49"                                    : { "DID" : [ '01' , '30' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "7" , "Stop_Bit" : "7"} ,

#F228
"Driver_Door_Key_Switch"                : { "DID" : [ '01' , '30' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "2" , "Stop_Byte" : "2" , "Start_Bit" : "0" , "Stop_Bit" : "0"} ,
"Lock_Unlock_RearButtonCmd"             : { "DID" : [ '01' , '30' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "2" , "Stop_Byte" : "2" , "Start_Bit" : "1" , "Stop_Bit" : "1"} ,
"ChildLock_Cmd_Left_DoorStatus"         : { "DID" : [ '01' , '30' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "2" , "Stop_Byte" : "2" , "Start_Bit" : "3" , "Stop_Bit" : "3"} ,
"ChildLock_Cmd_Right_DoorStatus"        : { "DID" : [ '01' , '30' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "2" , "Stop_Byte" : "2" , "Start_Bit" : "4" , "Stop_Bit" : "4"} ,
"ChildLock_Left_Request"                : { "DID" : [ '01' , '51' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "5" , "Stop_Bit" : "5"} ,
"ChildLock_Right_Request"               : { "DID" : [ '01' , '51' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "6" , "Stop_Bit" : "6"} ,
#F248
"VehSts_AutoParkButton"         : { "DID" : [ '01' , '31' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "1" , "Stop_Bit" : "1"} ,

#F051 , F150 , F247
"0x40AD_p_F051_A_Thr"           : { "DID" : [ '40' , 'AD' ] , "Byte_Or_Bit" : "Byte" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "0" , "Stop_Bit" : "7"} ,
"0x40AD_p_F051_ABSCheck"        : { "DID" : [ '40' , 'AD' ] , "Byte_Or_Bit" : "Byte" , "Start_Byte" : "1" , "Stop_Byte" : "1" , "Start_Bit" : "0" , "Stop_Bit" : "7"} ,
"0x40AD_p_F051_SpeedLimit"      : { "DID" : [ '40' , 'AD' ] , "Byte_Or_Bit" : "Byte" , "Start_Byte" : "2" , "Stop_Byte" : "2" , "Start_Bit" : "0" , "Stop_Bit" : "7"} ,
"0x40AD_p_F051_N"               : { "DID" : [ '40' , 'AD' ] , "Byte_Or_Bit" : "Byte" , "Start_Byte" : "3" , "Stop_Byte" : "3" , "Start_Bit" : "0" , "Stop_Bit" : "7"} ,
"0x40AD_p_F051_P_BrkThr"        : { "DID" : [ '40' , 'AD' ] , "Byte_Or_Bit" : "Byte" , "Start_Byte" : "4" , "Stop_Byte" : "5" , "Start_Bit" : "0" , "Stop_Bit" : "7"} ,
"0x40AD_p_F051_P_BrkThrBack"    : { "DID" : [ '40' , 'AD' ] , "Byte_Or_Bit" : "Byte" , "Start_Byte" : "6" , "Stop_Byte" : "7" , "Start_Bit" : "0" , "Stop_Bit" : "7"} ,

"0x0131_FrontWindshieldWiperSwitchSts"    : { "DID" : [ '01' , '31' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "2" , "Stop_Byte" : "2" , "Start_Bit" : "0" , "Stop_Bit" : "2"} ,
"0x0131_LDirectionSwitchSts"    : { "DID" : [ '01' , '31' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "2" , "Stop_Byte" : "2" , "Start_Bit" : "3" , "Stop_Bit" : "3"} ,
"0x0131_RDirectionSwitchSts"    : { "DID" : [ '01' , '31' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "2" , "Stop_Byte" : "2" , "Start_Bit" : "4" , "Stop_Bit" : "4"} ,
"0x0131_Hazard_Light"           : { "DID" : [ '01' , '31' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "2" , "Stop_Byte" : "2" , "Start_Bit" : "5" , "Stop_Bit" : "5"} ,

"0x0133_FlashBeamSwitchSts"     : { "DID" : [ '01' , '33' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "1" , "Stop_Bit" : "1"} ,
"0x0133_HighBeamSwitchSts"      : { "DID" : [ '01' , '33' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "0" , "Stop_Bit" : "0"} ,
"0x0133_LDirectionSwitchSts"    : { "DID" : [ '01' , '33' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "2" , "Stop_Bit" : "2"} ,
"0x0133_RDirectionSwitchSts"    : { "DID" : [ '01' , '33' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "3" , "Stop_Bit" : "3"} ,
"0x0133_Hazard_Light"           : { "DID" : [ '01' , '33' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "4" , "Stop_Bit" : "4"} ,
"0x0133_LChangeLaneSts"         : { "DID" : [ '01' , '33' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "5" , "Stop_Bit" : "5"} ,
"0x0133_RChangeLaneSts"         : { "DID" : [ '01' , '33' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "6" , "Stop_Bit" : "6"} ,
"0x0133_ParkLightCmd"           : { "DID" : [ '01' , '33' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" , "Stop_Byte" : "1" , "Start_Bit" : "0" , "Stop_Bit" : "0"} ,
"0x0133_LowBeamCmd"             : { "DID" : [ '01' , '33' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" , "Stop_Byte" : "1" , "Start_Bit" : "2" , "Stop_Bit" : "2"} ,

"0x0136_FrontWindshieldWasherSwitchSts"   : { "DID" : [ '01' , '36' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "0" , "Stop_Bit" : "0"} ,
"0x0136_FrontWindshieldWiperSwitchSts"    : { "DID" : [ '01' , '36' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "2" , "Stop_Bit" : "4"} ,

"0x0153_FrontWindshieldWasherSwitchSts"   : { "DID" : [ '01' , '53' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" , "Stop_Byte" : "1" , "Start_Bit" : "0" , "Stop_Bit" : "0"} ,

"0x0150_Front_Lateral_Left_TI"            : { "DID" : [ '01' , '50' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "2" , "Stop_Bit" : "2"} ,
"0x0150_Front_Lateral_Right_TI"           : { "DID" : [ '01' , '50' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "3" , "Stop_Bit" : "3"} ,
"0x0150_Rear_Lateral_Left_TI"             : { "DID" : [ '01' , '50' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" , "Stop_Byte" : "1" , "Start_Bit" : "1" , "Stop_Bit" : "1"} ,
"0x0150_Rear_Lateral_Right_TI"            : { "DID" : [ '01' , '50' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "1" , "Stop_Byte" : "1" , "Start_Bit" : "0" , "Stop_Bit" : "0"} ,

"Alarm_System"             : { "DID" : [ '29' , '47' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "0" , "Stop_Bit" : "0"} ,
"Country_Code"             : { "DID" : [ '29' , '47' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "2" , "Stop_Bit" : "2"} ,
"RF_Arming_Insertion"      : { "DID" : [ '29' , '47' ] , "Byte_Or_Bit" : "Bit" , "Start_Byte" : "0" , "Stop_Byte" : "0" , "Start_Bit" : "1" , "Stop_Bit" : "1"} ,

} 