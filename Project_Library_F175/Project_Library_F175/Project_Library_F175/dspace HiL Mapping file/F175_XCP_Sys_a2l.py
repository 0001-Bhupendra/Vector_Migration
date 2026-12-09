XCP_sys_a2l_map = {
#System Signals Name                    :   a2l file name
#Immobilizer
"sys_F001_VPSImmoEngineStartEnableCntrl" : "MCore_DeVPSImmoEngineStartEnableCntrl",
"sys_F232_TransponderAuthentication_Req" : "MCore_DeTransponderAuthenticationReq",
#"sys_F231_NBC_TxpFound_Info"             : "MCore_VF231_TxpFound_Info",
#"sys_F231_NBC_TxpID_Info"                : "MCore_VF231_TxpID_Info",
#"sys_F232_VPSImmoEngineMatchCntrl_ECMProgSts" : "MCore_VF232_VPSImmoEngineMatchCntrl_ECMProgSts",
#"sys_F232_VPSImmoEngineMatchCntrl_TxpSts" : "MCore_VF232_VPSImmoEngineMatchCntrl_TxpSts",
#"sys_F232_VPSImmoEngineMatchCntrl_IMMOMSG" : "MCore_VF232_VPSImmoEngineMatchCntrl_IMMOMSG",
#F005
"sys_F005_NBCCrashSts"                  :   "MCore_VF005_NBCCrashSts_CORRECT",
"sys_CrashSts"                          :   "MCore_VF005_CrashStatus",
#F008
"sys_F008_SBMT_Status"                  :   "MCore_DeSBMT_Status",
"sys_F008_BLSActivationSts"             :   "MCore_DeBLSActivationSts",
"sys_F092_SBMT_Enable_Dome_LockUnlock"  :   "MCore_DeSBMTEnableDomeLockUnlock",
"sys_F078_NBC_SBMT_Enable_Dome_Light"   :   "MCore_DeSBMTEnableDomeLight",
#TermCtrl
"sys_Tc_fahrzeuggeschwindigkeit_E2E"    :   "MCore_vVehSpd",
"sys_Tc_bKlemme15"                      :   "MCore_bKlemme15",
"sys_Tc_DeKeySwitchSts"                 :   "MCore_DeKeySwitchSts",
#F030
"sys_F601_PowerModeSts"                 :   "MCore_DePowerModeSts",
#F033
"sys_F033_RearFogSts"                   :   "MCore_VF033_actvRearFogSts",
#F041
"sys_F041_Backlight"                    :   "MCore_F041_Backlight",
"sys_F041_BacklightWindowFront"         :   "MCore_F041_BacklightWindowFront",
"sys_F041_BacklightWindowRearLeft"      :   "MCore_F041_BacklightWindowRearLeft",
"sys_F041_BacklightWindowRearRight"     :   "MCore_F041_BacklightWindowRearRight",
"sys_F041_BacklightChildLock"           :   "MCore_F041_BacklightChildLock",
"sys_F041_BacklightRearSeats"           :   "MCore_F041_BacklightRearSeats",

#F042
"sys_F042_NBC_LowBeamSts"               :   "MCore_VF042_LowBeamSts_1",
#F051
"sys_F051_SAELeftTurnReq"               :   "MCore_LeftTurnReq",
"sys_F051_SAERightTurnReq"              :   "MCore_RightTurnReq",

#"sys_F051_SAELeftTurnReq"               :   "MCore_LeftTurnReq_0",
#"sys_F051_SAERightTurnReq"              :   "MCore_RightTurnReq_0",
"sys_F051_LateralLeftTurnFail"          :   "MCore_LateralLeftTurnFail" ,
"sys_F051_LateralRightTurnFail"         :   "MCore_LateralRightTurnFail" ,
"sys_F051_CentralLeftTurnFail"          :   "MCore_CentralLeftTurnFail" ,
"sys_F051_CentralRightTurnFail"         :   "MCore_CentralRightTurnFail" ,
"sys_F056_NBCHazardReqInfo"             :   "MCore_DeVF056_NBCHazardReqInfo",
"sys_F051_HazardButtonSts"       :   "MCore_HazardButtonSts",
"sys_F051_Stop_Lateral_Left_Light_Fail" :   "MCore_Stop_Lateral_Left_Light_Fail" ,
"sys_F051_Stop_Lateral_Right_Light_Fail" :  "MCore_Stop_Central_Right_Light_Fail" ,

#F056   
"sys_F056_NBCBrakePedalStsInfo"         :   "MCore_DeVF056_NBCBrakePedalStsInfo",
"sys_F056_BLS_HW_Sts"                   :   "MCore_DeVF056_BLS_HW_Sts",

#F057
"sys_F057_LeftStopTurnReq"              :   "MCore_LeftStopTurnReq",
"sys_F057_RightStopTurnReq"             :   "MCore_RightStopTurnReq",
"sys_F057_Stop_Light_Req"               :   "MCore_Stop_Light_Req",
"sys_F057_Stop_Lateral_Left_Light_Fail" :   "MCore_Stop_Lateral_Left_Light_Fail" ,
"sys_F057_Stop_Central_Left_Light_Fail" :   "MCore_Stop_Central_Left_Light_Fail" ,
"sys_F057_Stop_Lateral_Right_Light_Fail" :  "MCore_Stop_Lateral_Right_Light_Fail" ,
"sys_F057_Stop_Central_Right_Light_Fail" :  "MCore_Stop_Central_Right_Light_Fail" ,

#F061
"sys_F061_ReverseGearSts"               :   "MCore_Unconnected_ReverseGearSts",

#F078
"sys_F078_RearLightAlignment_Internal"  :   "MCore_DeRearLightAlignment_Led",
"sys_F078_ExternalBacklightActivation"  :   "MCore_Unconnected_DeExternalBacklightActivation",
#"sys_F078_CeilingSts"                        :   "MCore_DeCeilingSts",
"sys_F078_CeilingSts"                        :   "MCore_Unconnected_CeilingSts",
#F091
"sys_F091_NBC_OpenCloseDoorPositionLightCmd" :   "MCore_DeOpenCloseDoorPositionLightCmd",
"sys_F301_NBC_TrunkFOBSearchRequest"    :   "MCore_DeTrunkFOBSearchRequest",
"sys_F091_NBC_DriverDoorSts"            :   "MCore_DeDriverDoorSts_0",
"sys_F091_NBC_PsngrDoorSts"             :   "MCore_DePsngrDoorSts",
"sys_F091_NBC_RearLeftDoorSts"          :   "MCore_DeRearLeftDoorSts",
"sys_F091_NBC_RearRightDoorSts"         :   "MCore_DeRearRightDoorSts",
#F104
"sys_F104_NBC_WindowsFunctionKeyOffSts" :   "MCore_DeWindowsFunctionKeyOffSts",
"sys_F104_WMRR_Movement_Command"        :   "MCore_DeWMRR_Movement_Command",
"sys_F104_WMRL_Movement_Command"        :   "MCore_DeWMRL_Movement_Command",
"sys_F104_WLML_Movement_Command"        :   "MCore_DeWLML_Movement_Command",
"sys_F104_WLMR_Movement_Command"        :   "MCore_DeWLMR_Movement_Command",
#F228
"sys_F228_VPSExtMirrorUnlockCntrl" :         "MCore_DeVPSExtMirrorUnlockCntrl",
"sys_F228_RightChildLockCntrlInt" :         "MCore_VF228_actvRiChdLockCtrlInt",
"sys_F228_LeftChildLockCntrlInt" :         "MCore_VF228_actvLeChdLockCtrlInt",

"sys_F228_TrunkCloseLockCmd" :         "MCore_DeTrunkCloseLockCmd",
"sys_F228_VPSExtMirrorLockCntrl":   "MCore_DeVPSExtMirrorLockCntrl",
"sys_F228_RFtrunk_VPSTrunkUnlockCntrl" : "MCore_DeRFTrunk_VPSTrunkUnlockCntrl",
"sys_F228_WAL_Activation" : "MCore_DeWAL_Activation",
"sys_F228_RearButtonDoorLockCntrl"      : "MCore_VF228_stRearButtonDoorLockCtrl",
"sys_F228_RearButtonDoorUnlockCntrl"  : "MCore_VF228_stRearButtonDoorUnlckCtrl",
"sys_F228_WelcomeInCarActCntrl"         :   "MCore_VF228_actvWelcomeInCarCtrl",
"sys_F228_WelcomeInCarDisactCntrl"      :   "MCore_VF228_actvWelcomeInCarDisactCtrl",

"sys_F228_AutoOpenSts"                  :   "MCore_VF228_actvAutoOpenSts",
"sys_F228_AutoCloseSts"                 :   "MCore_VF228_actvAutoClsSts",

"sys_F228_MKRDoorLockCntrl"             :   "MCore_VF228_stMKRDoorLockCtrl",
"sys_F228_MKRDoorUnlockCntrl"           :   "MCore_VF228_stMKRDoorUnlckCtrl",

"sys_F228_VPSDoorLockCntrl"             :   "MCore_DeVPSDoorLockCntrl",

"sys_F228_VPSModeDoorUnlockCntrl"       :   "MCore_DeVPSModeDoorUnlockCntrl",
"sys_F228_VPSModeDoorUnlockIntCntrl"    :   "MCore_DeVPSModeDoorUnlockIntCntrl",
"sys_F228_VPSDoorUnlockCntrl"           :   "MCore_DeVPSDoorUnlockCntrl",

"sys_F228_RF_VPSTrunkLockCntrl"         :   "MCore_DeRF_VPSTrunkLockCntrl",
"sys_F228_RF_VPSTrunkUnlockCntrl"       :   "MCore_DeRF_VPSTrunkUnlockCntrl",
"sys_F228_VPSTrunkUnlockCntrl"          :   "MCore_DeVPSTrunkUnlockCntrl",

"sys_F228_RFTrunkOpenCmd"               :   "MCore_DeTrunkOpenCmd",
"sys_F228_RF_VPSTrunkReleaseReqCntrl"   :   "MCore_DeRF_VPSTrunkReleaseReqCntrl",

"sys_F228_VPSAlarmONCntrl"              :   "MCore_DeVPSAlarmONCntrl",
"sys_F228_VPSAlarmOFFCntrl"             :   "MCore_DeVPSAlarmOFFCntrl",

"sys_F228_VPSBlinkUnlockCntrl"          :   "MCore_VF228_actvVPSBlinkUnlckCtrl",
"sys_F228_VPSBlinkLockCntrl"            :   "MCore_VF228_actvVPSBlinkLockCtrl",
"sys_F228_FobRequest"                   :   "MCore_DeFobRequest",
"sys_F228_VPSDoorLockCntrl2"            :   "MCore_DeVPSDoorLockCntrl2",
"sys_F228_VPSAlarmOFFCntrl_NoMUW"            :   "MCore_DeVPSAlarmOFFCntrl_NoMUW",
"sys_F228_VPSAlarmONCntrl_NoMUW"            :   "MCore_DeVPSAlarmONCntrl_NoMUW",
"sys_F228_Interior_Lock"            :   "MCore_DeInteriorLock",
"sys_F228_Interior_Alarm"            :   "MCore_DeInteriorLockAlarm",
"sys_F228_TrunkCloseLockCmd"            :   "MCore_DeTrunkCloseLockCmd",
"sys_F228_WalkAwayEnable"            :   "MCore_DeWalkAwayEnable",
"sys_F228_PassengerPresence"            :   "MCore_DePassengerPresence",
"sys_F228_DriverPresence"            :   "MCore_DeDriverPresence",

#F248
"sys_F248_AutoEPBButtonSts"            :   "MCore_AutoEPBButtonSts",

#F119
"sys_F119_FoldMirrorSts_KeyOff"            :   "MCore_DeFoldMirrorSts",

#F247
"sys_F247_ParkLightCmd"                 :   "MCore_DeParkLightCmd",
"sys_F247_LowBeamCmd"                   :   "MCore_DeLowBeamCmd",
"sys_F247_RearFogCmd"                   :   "MCore_DeRearFogCmd",
"sys_F247_DRLCmd"                       :   "MCore_DeDRLCmd",
"sys_F247_FrontPosLightCmd"             :   "MCore_DeFrontPosLightCmd",
"sys_F247_RearPositionCmd"              :   "MCore_DeRearPositionNightCmd",
"sys_F247_SideMakerCmd"                 :   "MCore_DeSideMarkerCmd",
"sys_F247_PlateLightCmd"                :   "MCore_DePlateLightCmd",
"sys_F247_FlashBeamCmd"                 :   "MCore_DeHighBeamFlashCmd",
"sys_F247_HighBeamCmd"                  :   "MCore_DeHighBeamCmd",
"sys_F247_AFSReq"                       :   "MCore_DeAFSReq",
"sys_F247_AHBFeature"                   :   "MCore_DeAHBFeature",
"sys_F247_LCU_Ready"                    :   "MCore_DeLCU_Ready",

#F027
"sys_F247_SideMarkerCmd"                 :   "MCore_DeSideMarkerCmd",
"sys_F057_InternalRearLeftStopLightCmd"  :   "MCore_ExternalRearLeftStopLightCmd",
"sys_F027_NBC_RightPartialParkingStatus" : "MCore_RightPartialParkingStatus",
"sys_F027_NBC_LeftPartialParkingStatus"  : "MCore_LeftPartialParkingStatus",
"sys_F051_TILightDeactivationRqt"      : "MCore_De_TILightDeactivationRqt",

#F301
"sys_F301_NBC_FHatchSts"                :   "MCore_VF301_FHatchSts",
"sys_F301_NBC_TrunkExtCntrl"            :   "MCore_DeTrunkExtCntrl",
"sys_F301_NBC_VPSTrunkDoorLockCntrl"    :   "MCore_DeVPSTrDoorLockCtrl",
"sys_F301_NBC_EngineBonnetSts_LH"       :   "MCore_VF301_EngineBonnetSts_LH_0",
"sys_F301_NBC_EngineBonnetSts"          :   "MCore_VF301_EngineBonnetSts_0",
"sys_F301_NBC_TrunkFOBSearchRequest"    :   "MCore_DeTrunkFOBSearchRequest",
"sys_F301_TrunkInternallButton"    :   "MCore_DeTrunkInternalButton",
#not in req
"sys_F301_NBC_TrunkSts"                 :   "MCore_DeTrunkSts",
"sys_F301_NBC_VPSTrunkSts"              :   "MCore_VF301_VPSTrunkSts_0",
#F506
"sys_F506_EngineSts"                    :   "MCore_VF506_EngineSts",
"sys_F506_StopStartSts"                 :   "MCore_VF506_StopStartSts",
"sys_NBCAutoStopEnableSts"              :   "MCore_NCL_NCL_AutoStopEnableSts_2",
"sys_NBCAutoStopStartSts"               :   "MCore_NCL_NCL_AutoStopStaySts_2",
"sys_F301_TrunkExternalButton"          :   "MCore_Unconnected_DeTrunkExternalButton",

"sys_MCore_Unconnected_StMon_133"       : "MCore_Unconnected_StMon_133",


#F516
"sys_F516_NBC_EngineOnFobLeftVeh"       :   "MCore_DeEngineOnFobLeftVeh",
"sys_F104_CIDOnBoard"       :   "MCore_DeCIDOnBoard_0",
#F858
"sys_F858_NBC_Night_DaySts_for_IE"      :   "MCore_DeNightDaySts_for_IE",
#F092
"sys_F092_LockUnlockDoorActivation" : "MCore_DeLockUnlockDoorActivation",
"sys_Lock_Unlock_Trunk_fromLCC"         :   "MCore_VF092_actvLockUnlckTrfromLCC",
"sys_F092_SBMT_Enable_Dome_LockUnlock"  :   "MCore_DeSBMTEnableDomeLockUnlock",
"sys_F092_TrunkAutomaticLock"           :   "MCore_VF092_actvTrAutLock",
"sys_F092_VPSLockValidData"             :   "MCore_DeVPSLockValidData",
"sys_F092_LockUnlock_ButtonFbkLed"             :   "MCore_DeLock_Unlock_ButtonFbkLed",

"sys_F092_VPSDriverDoorSts"             :   "MCore_DeVPSDriverDoorSts",
"sys_F092_VPSPsngrDoorSts"              :   "MCore_DeVPSPsngrDoorSts",
"sys_F092_VPSRearLeftDoorSts"           :   "MCore_DeVPSRearLeftDoorSts",
"sys_F092_VPSRearRightDoorSts"          :   "MCore_DeVPSRearRightDoorSts",

"sys_F092_VPSDoorSts"                   :   "MCore_DeVPSDoorSts_0",

#F150
"sys_F150_FrontWindShieldWasherSts"                         :  "MCore_Unconnected_DeFrontWindshieldWasherSts" ,
"sys_F150_FrontWindShieldPark"                              :  "MCore_Unconnected_DeFrontWindshieldPark" ,
"sys_F150_AutomaticWindShieldWiperCommandActivation"        :  "MCore_DeAutoWindshieldWiperCmd" ,
"sys_F150_WiperInPark"                                      :  "MCore_DeWiperInPark",
"sys_F150_NBCtoWSM_Wiping_Frq_Request_QM_Int"               :  "MCore_Wiping_Frq_Request_0",
"sys_F150_NBCtoWSM_Immediate_Stop_QM_Int"                   :  "MCore_Immediate_Stop_0",
"sys_F150_FrontWindShieldWiperSts"                          :  "MCore_Unconnected_DeFrontWindshieldWiperSts",
"sys_WiperSpeed"                                            :  "MCore_Unconnected_DeWiperSpeed_int",
"sys_F150_int_immediate_stop_bonnet"                        :  "Mcore_immediate_stop_bonnet",
"sys_F150_int_immediate_stop_cranking"                      :  "Mcore_immediate_stop_cranking",
"sys_F150_int_immediate_stop_carwash"                       :  "Mcore_immediate_stop_carwash", 
"sys_F150_Intermittence_Active"  							:  "Mcore_intermittence_active",
"sys_F150_RLS_Wiping_Continuous"                            :  "Mcore_RLS_Wiping_Continuous",
"sys_LimpHome"                                              :  "MCore_LimpHomeActivation",
"sys_WiperWasherActive"  							        :  "Mcore_WiperWasherActive",


#F147
"sys_HW_CamSignal"                                          :  "MCore_DERearwiperCamsignal" ,
"sys_F147_RearWindowWasherSts"                              :  "MCore_DeRearWindowWasherSwitchSts" ,

#F601
"sys_F601_PowerModeSts"                 :   "MCore_DePowerModeSts",

#F812
"sys_F812_ChargingFOBSearchRequest"  : "MCore_DeChargingFOBSearchRequest",

#F908
"sys_F040_UserPresence"    : "MCore_UserPresence",
"sys_F702.NBCActivityInProgress"   : "MCore_NBCActivityInProgress",

#F868
"sys_F868_RimHeating"                 :   "MCore_VF868_RimHeatingFbk",
"sys_F868_RimHeating_0"                 :   "MCore_VF868_RimHeatingFbk_0",
#"sys_F868_RimHeating"                 :   "Rte_Ms_000979_VF868_RimHeatingFbk",
#"sys_F868_RimHeating"                 :   "MCore_SteeringRimHeaterCmd",
"sys_F868_RimHeatingOld"              :   "MCore_DeRimHeatingOld",
"sys_F868_CrankingActv"               :   "MCore_DeCrankingActv",
"sys_F868_HeatingChngCrank"           :   "MCore_DeHeatingChngCrank",

#F267
#"sys_F267_NBC_SMBT_Enable_Glovebox"                         :  "MCore_DeSBMT_Enable_Glovebox",
#"sys_F267_NBC_SMBT_Enable_Glovebox"                         :  "MCore_bElvEntriegelt_0",
"sys_F267_NBC_SMBT_Enable_Glovebox"                         :  "MCore_VF267_SBMT_Enable_Glovebox",
#F087
"sys_F087_VPSAlarmState"             : "MCore_StateOfAlarmSystem",
"sys_F087_TheftAlarmStatus"                                 : "MCore_DE_TheftAlarmStatus",
"sys_F087_AlarmState"                                       : "MCore_StateOfAlarmSystem",
"sys_F228_VPSBlinkUnlockCntrl"                              :   "MCore_VF228_actvVPSBlinkUnlckCtrl",
"sys_F228_VPSBlinklockCntrl"                                :   "MCore_VF228_actvVPSBlinkLockCtrl",
"sys_F091_NBC_STS_DRS_DriverDoorSts"                        :   "MCore_DeDriverDoorSts",
"sys_F091_NBC_STS_DRS_PsngrDoorSts"                         :   "MCore_DePsngrDoorSts",
"sys_F091_NBC_STS_DRS_RearLeftDoorSts"                      :   "MCore_DeRearLeftDoorSts",
"sys_F091_NBC_STS_DRS_RearRightDoorSts"                     :   "MCore_DeRearRightDoorSts",
"sys_LIN_SlotSchedule"                                      :  "MCore_LIN_SlotSchedule_VF087",
"sys_F087_VPSAlarmStartWarningCntrl"                        :  "MCore_DE_VPSAlarmStartWarningCntrl",
"sys_ExclAMSts"                                             : "MCore_Rte_CPim_VF087_PIM_NV_AlarmState_2",
"sys_ExclASUSts"                                            : "MCore_Rte_CPim_VF087_PIM_NV_AlarmState[03]",
"sys_ExclBonnetSts"                                         : "MCore_Rte_CPim_VF087_PIM_NV_AlarmState[04]",
"sys_ExclDriverDoor"                                        : "MCore_Rte_CPim_VF087_PIM_NV_AlarmState[05]",
"sys_ExclPsngrDoor"                                         : "MCore_Rte_CPim_VF087_PIM_NV_AlarmState[06]",
"sys_ExclTrunkSts"                                          : "MCore_Rte_CPim_VF087_PIM_NV_AlarmState[07]",
"sys_ExclUMSts"                                             : "MCore_Rte_CPim_VF087_PIM_NV_AlarmState_8",
"sys_ExclRearRightDoor"                                     : "MCore_Rte_CPim_VF087_PIM_NV_AlarmState[10]",
"sys_ExclRearLeftDoor"                                      : "MCore_Rte_CPim_VF087_PIM_NV_AlarmState[11]",
"sys_ExclDriverDoorWAL"                                     : "MCore_Rte_CPim_VF087_PIM_NV_AlarmState[14]",
"sys_ExclPsngrDoorWAL"                                      : "MCore_Rte_CPim_VF087_PIM_NV_AlarmState[15]",
"sys_ExclMUWSts"                                            : "MCore_Rte_CPim_VF087_PIM_NV_AlarmState[16]",
"Sys_LIN_SlotSchedule"                                      : "MCore_LIN_SlotSchedule_VF087",
"sys_SelfArmingRunningSt"                                   : "MCore_SelfArmingRunningSt_VF087",
"sys_F087_VPSAlarmStartWarningCntrl"                        : "MCore_DE_VPSAlarmStartWarningCntrl",
"sys_F087_VPSAlarmBlinkCntrl"                               : "MCore_DeVPSAlarmBlinkCntrl",
"sys_ArmingDisarming_Beep_Generation"                       : "MCore_Par_ArmingDisarmingBeepGeneration_VF087",
"sys_F301_EngineBonnetSts_LH"                               : "MCore_VF301_EngineBonnetSts_LH_0",
"sys_F301_EngineBonnetSts"                                  : "MCore_VF301_EngineBonnetSts",
"sys_Passive_Self_Arming"                                   : "MCore_Par_PassiveSelfArmingEnabling_VF087",
"sys_Auto_Restoring_Warning"                                : "MCore_Par_AutoRestoringWarningForGuarded_VF087",
"sys_Passive_SelfArming"                                   : "MCore_Par_PassiveSelfArmingEnabling_VF087",
"sys_Self_Arming_Upon_Last_Door_Opening"                    : "MCore_Par_SelfArmingUponLastDoor_VF087",
"sys_Self_Arming_TimeOut"                                   : "MCore_Par_SelfArmingTimeOut_VF087",
"sys_Anti_tilt_Surveillance"                                : "MCore_Par_SelfArmingAntiTiltSurveilliance_VF087",
"sys_Volumetric_Surveillance"                               : "MCore_Par_SelfArmingVolumetricSurveillance_VF087",
"sys_Arming_Disarming_Beep_Generation"                      : "MCore_Par_ArmingDisarmingBeepGeneration_VF087",
"sys_Arming_Disarming_Blinker_Generation"                   :"MCore_Par_ArmingDisarmingBlinkerGeneration_VF087",
"sys_Blinker_during_self_Arming"                            :"MCore_Par_BlinkerDuringSelfArming_VF087",
"sys_Duration_Time_of_blinker_activation"                   :"MCore_Par_DurationTimeOfCycleActivation_VF087",
"sys_Pause_between_alarm_cycle"                             :"MCore_Par_PauseBetweenAlarmCycles_VF087",
"sys_Total_Number_Alarm_Cycle"                              :"MCore_Par_TotNumberOfAlarmCycles_VF087",
"sys_Number_Cycle_Door_Trunk"                               :"MCore_Par_NumberOfCyclesDoors_VF087",
"sys_Number_Cycle_Vol_Anti_tilt_Sensor"                     :"MCore_Par_NumberOfCyclesVolAntiTiltSens_VF087",
"sys_Number_Cycle_wire_cutting"                             :"MCore_Par_NumberOfCyclesWireCut_VF087",
"sys_Number_Blinker_additional_Cycle"                       :"MCore_Par_NumberOfBlinkAdditionalCycles_VF087",
"sys_Duration_Time_Siren_Activation"                        :"MCore_Par_DurationTimeOfCycleActivation_VF087",


}
