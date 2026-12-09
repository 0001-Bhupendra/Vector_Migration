# Database summary

## DBC files

| File | Messages | Signals | Nodes (senders) |
|---|---|---|---|
| 1633724- F244_DBC_2025_10_31_BH_CAN.dbc | 174 | 1479 | BCM, ELL, ELR, ERL, ERR, KHD, N3P, NAG, NAP, NCL, NCP, NPR, NSP, NVO, PLG, RSH, RSL, RSR, SGW, Vector__XXX |
| DEBUG_msgs 4.dbc | 4 | 60 | BCM |
| F244_DBC_2026_07_07_BODY_CAN.dbc | 155 | 1183 | BCM, NAB, NVO, SGW |
| MODIFIED_F244_DBC_2024_10_04_ACCESS_CAN.dbc | 40 | 394 | BCM, NPE |

## LDF files

| File | Speed | Master | Slaves | Frames | Signals |
|---|---|---|---|---|---|
| LIN_F244_2024_04_26_BCM_LIN1.ldf | 19.2 kbit/s | BCM | MCL, WLML, DIAG_TESTER_LIN1 | 7 | 69 |
| LIN_F244_2024_04_26_BCM_LIN2.ldf | 19.2 kbit/s | BCM | ASU, DIAG_TESTER_LIN2 | 6 | 51 |
| LIN_F244_2024_04_26_BCM_LIN5.ldf | 19.2 kbit/s | BCM | WLRL, DIAG_TESTER_LIN5 | 2 | 34 |
| LIN_F244_2025_05_23_BCM_LIN3.ldf | 19.2 kbit/s | BCM | DIAG_TESTER_LIN3, ALM, LCC, RLL, RLR | 8 | 76 |
| LIN_F244_2025_05_23_BCM_LIN4.ldf | 19.2 kbit/s | BCM | MCR, WLMR, DIAG_TESTER_LIN4 | 7 | 69 |
| LIN_F244_2025_05_23_BCM_LIN6.ldf | 19.2 kbit/s | BCM | WLRR, DIAG_TESTER_LIN6, NCF | 6 | 70 |
| LIN_F244_2025_05_23_BCM_LIN7.ldf | 19.2 kbit/s | BCM | NVD, DIAG_TESTER_LIN7, MJC | 6 | 53 |
| LIN_F244_2025_05_23_BCM_LIN8.ldf | 19.2 kbit/s | BCM | RLS, WSM, DIAG_TESTER_LIN8, WSMs | 10 | 99 |

## A2L: rbd_bcm_FER_MCore_VMs_HW217.a2l

- ASAP2 version: 1 61
- Measurements: 4550, characteristics: 0
- XCP transport entries: CAN=3, TCP/IP=1, UDP/IP=3
- Events: 2ms time synchronous, 10ms time synchronous, 100ms time synchronous

## CDD: NBC_Ferrari_BCM_2.9(mergedversion).cdd

- ECU qualifier: `NBC`
- Diagnostic instances: 1605
- Protocol services: DSC, ER, SA_RSD, SA_SK, CC, TP, CDTCS, ROE_NRAE, ROE_RAE, RDBI, RDBPI_SASR, RDBPI_SAMR, RDBPI_SAFR, RDBPI_SS, RDBPI_SSA, DDDI_DBNPID, DDDI_CNPDDDID, WDBI, CDI, RDI_RDTCBSM, RDI_RNODTCBSMR, RDI_RDTCBSMR, RDI_RSIODTC, RDI_RFCDTC, RDI_RMRCDTC, IOCBI_RCTECU, IOCBI_RTD, IOCBI_FCS, IOCBI_STA, RC_STR, RC_STPR, RC_RRR, RD, TD, RTE, _01_Request_current_powertrain, _03_Request_emission_related_DTC, _07_Request_emission_related_DTC_detected_during_current_or_last_completed_DC, _09_Request_vehicle_information, _04_Clear_reset_emission_related_diagnostic_information, _06_Request_on_board_monitoring_test_results_for_specific_monitored_systems, _08_Request_control_of_on_board_system_test_or_component, _02_Request_powertrain_freeze_frame_data_1, RDBI_DNPI, RDBI_DI_SAFR, RDBI_DI_SAMR, RDBPI_DI_SASR, DDDI_CADDDID, DDDI_DBPID, DDDI_CPDDDID, RDBI_DPI, _22_ReadDataByIdentifier_Periodic_identifier, RDI_RDTCSRBDTCN, _19_ReadDtcInformation_Report_DTC_extended_data_record_by_DTC_number, _19_ReadDtcInformation_Report_number_of_DTC_by_status_mask, _0A_Request_emission_related_DTC_with_permanent_status
