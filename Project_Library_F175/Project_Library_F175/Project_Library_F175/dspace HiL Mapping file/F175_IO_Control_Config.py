      
IO_Control_config = { 
"PositionLightFrontRight"                   : { "DID" : ['01','60'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
#F301
"Trunk_Latch_Motor_Pos_Cntrl"               : { "DID" : ['5A','29'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"Trunk_Latch_Motor_Neg_Cntrl"               : { "DID" : ['5A','30'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,

#F228
"ChildLock_Left_LED"                        : { "DID" : ['50','13'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"ChildLock_Right_LED"                       : { "DID" : ['51','13'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"ChildLock_Ctrl_Gnd"                       : { "DID" : ['51','14'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"Lock_Unlock_Rear_Door_Light"               : { "DID" : ['5A','51'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,


#Shashi - F051 , F150 , F247
"Rear_Right_Turn_Light"                     : { "DID" : ['50','05'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"Rear_Left_Turn_Light"                      : { "DID" : ['50','06'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"Front_and_Lateral_Left_Turn_Light"         : { "DID" : ['50','09'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"Front_and_Lateral_Right_Turn_Light"        : { "DID" : ['50','0A'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"Hazard_LED"                                : { "DID" : ['50','17'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"Front_Wiper_First_Speed"                   : { "DID" : ['50','30'] , "Value_ON" : "1" , "Value_OFF" : "0" } ,
"Front_Wiper_Second_Speed"                  : { "DID" : ['50','30'] , "Value_ON" : "2" , "Value_OFF" : "0" } ,
"Front_Windshield_Washer_Pump"              : { "DID" : ['50','32'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"Rear_Washer_Pump"                          : { "DID" : ['50','33'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"Hazard_LED"                                : { "DID" : ['50','17'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"Left_Headlamp_Supply_Relay"                : { "DID" : ['51','10'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"Right_Headlamp_Supply_Relay"               : { "DID" : ['5A','10'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"Light_Control_Unit_Supply"                 : { "DID" : ['5A','28'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,

#F027
"Side_Marker_Front_Right_Rear_Left"         : { "DID" : ['50','02'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"Side_Marker_Front_Left_Rear_Right"          : { "DID" : ['51','02'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"Rear_Central_Right_Position_Light"         : { "DID" : ['50','04'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"Rear_Central_Left_Position_Light"         : { "DID" : ['50','07'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"Trunk_Status_HW"                          : { "DID" : ['5A','50'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"Rear_Left_Position_Light"                  : { "DID" : ['50','07'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"Rear_Right_Position_Light"                  : { "DID" : ['50','04'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,


#F078
"Trunk_Lights"                              : { "DID" : ['50','0F'] , "Value_ON" : "1" , "Value_OFF" : "0" } ,
"L_R_Feet_Lights"                           :{ "DID" : ['50','1B'] , "Value_ON" : "1" , "Value_OFF" : "0" } , #front_feet
"Rear_Ceiling_Lights"                       :{ "DID" : ['5A','57'] , "Value_ON" : "1" , "Value_OFF" : "0" } ,
"Feet_Rear_Lights"                          :{ "DID" : ['5A','25'] , "Value_ON" : "1" , "Value_OFF" : "0" } ,
"Puddle_Lights"                             :{ "DID" : ['50','0E'] , "Value_ON" : "1" , "Value_OFF" : "0" } ,
#Chandan - F008, F030, F041, F057, F061
"SBMT"                                      : { "DID" : ['51','4B'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"LicensePlateLight"                         : { "DID" : ['50','0B'] , "Value_ON" : "1" , "Value_OFF" : "0" } ,
"Backlights"                                : { "DID" : ['50','12'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"BacklightWindowFront"                      : { "DID" : ['50','14'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"BacklightChildLock"                        : { "DID" : ['50','15'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"BacklightWindowRearRight"                  : { "DID" : ['5A','21'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"BacklightWindowRearLeft"                   : { "DID" : ['5A','24'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"BacklightLockUnlockRear"                   : { "DID" : ['5A','55'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"LowBeam"                                   : { "DID" : ['50','10'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"HighBeam"                                  : { "DID" : ['50','11'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"ExtRearRightStopLight"                     : { "DID" : ['50','0C'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"ExtRearLeftStopLight"                      : { "DID" : ['50','0D'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"IntRearRightStopLight"                     : { "DID" : ['50','1C'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"IntRearLeftStopLight"                      : { "DID" : ['50','1D'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,
"ReverseGearLight"                          : { "DID" : ['50','43'] , "Value_ON" : "255" , "Value_OFF" : "0" } ,

#F002 #F082

"FuelFlapUnlock"     : { "DID" : ['50','20'] , "Value_ON" : 1, "Value_OFF" : "0" } ,
"FuelFlapLock"     : { "DID" : ['50','21'] , "Value_ON" : 1, "Value_OFF" : "0" } ,

#F267

"GloveboxActuationSignal"                   : { "DID" : ['5A','20'] , "Value_ON" : 1, "Value_OFF" : "0" } ,

#F868

"SteeringWheelHeaterActuation"              : { "DID" : ['5A','26'] , "Value_ON" : "255", "Value_OFF" : "0" } ,

#F834
"HornActuationRelay"                        : { "DID" : ['43','0B'] , "Value_ON" : 0, "Value_OFF" : "1" } ,
"HORN_RLY"                        : { "DID" : ['50','36'] , "Value_ON" : 255, "Value_OFF" : "0" } ,

#F126
"RHeatedWindow"                             : { "DID" : ['50','24'] , "Value_ON" : 255, "Value_OFF" : "0" } ,

#F033
"HWRearFogLights"                           : { "DID" : ['50','45'] , "Value_ON" : 255, "Value_OFF" : "0" } ,
#F087

"Deterrence_LED"                            : { "DID" : ['51','31'] , "Value_ON" : 255, "Value_OFF" : "0" } ,
"Alarm_System_Supply"                            : { "DID" : ['5A','27'] , "Value_ON" : 255, "Value_OFF" : "0" } ,
    }
