# XIL variable cross-check

Unique variable paths: 126

## By category

- bus_signal_in_dbc: 48
- bus_message_not_in_provided_dbc: 37
- bus_helper: 29
- hil_io_model: 10
- other: 1
- bus_message_in_dbc_signal_missing: 1

## Bus variables by channel

- C1_CAN: bus_signal_in_dbc=10, bus_message_not_in_provided_dbc=10, bus_helper=5
- C2_CAN: bus_message_not_in_provided_dbc=3, bus_signal_in_dbc=2
- CAN: bus_signal_in_dbc=36, bus_helper=24, bus_message_not_in_provided_dbc=24, bus_message_in_dbc_signal_missing=1

## Messages not found in the provided DBCs (per channel)

- C1_CAN (6): BRAKE_FE3, STATUS_C_NCM2, UDS_DIAG_REQ_FUNC, VEHSTAT, WAKE_C_NCM, WAKE_C_NFR
- C2_CAN (3): WAKE_C_ADC, WAKE_C_ASM, WAKE_C_CDC
- CAN (12): NWM_HUD, NWM_MKF, NWM_MKR, NWM_NIT, NWM_NPS, NWM_NQS, NWM_NSW, NWM_PIP, STATUS_ELL, STATUS_ELR, STATUS_ERL, STATUS_ERR

## HIL I/O model areas (need VT System / IO mapping)

- Klemmensteuerung: 3 variables
- Cockpittaster: 2 variables
- ZV_DWA: 2 variables
- Aussenlicht_Heck: 1 variables
- Blinker_Warnblinker: 1 variables
- Gangwahl: 1 variables
