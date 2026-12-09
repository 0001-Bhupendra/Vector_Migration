# import Libraries
import time
import platform 
# set global Variables 

#----------------------------------------
# Ermittlung des Offlinemodes um an Testfallentwicklungs-PCs die Wartezeit auf NULL zu setzen
#----------------------------------------

HiLPC = ['LR-X3244','LR-X3642','LR-X6559','Lr-x6559', 'LR-X3248', 'ABTZ04FO','ABTZ0CX3', 'LR-X6858', 'LR-X3245', 'LR-X6440', 'KOR1041049', 'LR-X6144', 'LR-Z2949', 'KOR1052808', 'KOR1074129', 'LR-Z4325', 'LR-Z4969', 'LR-Z4961']


if platform.node() in HiLPC:
    OfflineMode_BOSCH = 0
else:
    OfflineMode_BOSCH = 1



MQB_Variant = "VW"
#MQB_Variant = "Audi"

#----------------------------------------
# Spannung
#----------------------------------------

NormalVoltage       = 13
OverVoltage         = 17
UnderVoltage        = 8
CurrentVoltage      = NormalVoltage # aktuell verwendete Spannung
VoltageTolerance    = 1             # Messtolleranz bei der Klassifikation (Max/Min = CurentVoltage +/- Tolerance)
DeltaVoltage        = 0.0           # Spannungsabfall zwischen Netzteil und Steuergeraet
KL31                = 0.0
CurrentTolerance    = 0.1
maxCurrent          = 50            # max Strom 30A

#----------------------------------------
# Reportgenerierung
#----------------------------------------
LenghtMappingContainer              = 10
LenghtVariable                      = 45
LenghtUnit                          = 10
StimulationClassificationStartTime  = 0.0
ClassificationTimeOut               = 0
ClassificationEndTime               = 0.0
DeltaTime                           = 0.0
SequenceStartTime                   = 0.0
StimulationList                     = []
ClassificationList                  = []
clsResult                           = 0
clsOk                               = 0
CaptureStatusIst                    = 0
readValueFromHiL                    = 0
clsResultDict                       = {}    #Dictionary fuer das temporaere speichern von gelesenen Modellgroessen
TestBodyResult                      = "Failed"
TestStepResultListe                 = []
SounderCode                         = 0xFF
aktuelleAnpassung                   = {}
aktuelleParametrierung              = {}
aktuelleKodierung                   = {}    #Dictionary fuer das temporaere speichern der Kodierung
lokaleAnpassung                     = {}
lokaleParametrierung                = {}
KlassifikationswerteDict            = {}
StimulationswerteDict               = {}
Messlaengen_Verriegeln_Plus         = []
Messlaengen_Verriegeln_Minus        = []
Messlaengen_Safe_Plus               = []
#----------------------------------------
# Color definition
#----------------------------------------
black   = (0  ,0  ,0  )
red     = (255,0  ,0  )
green   = (0  ,128,0  )
blue    = (0  ,0  ,255)
yellow  = (255,255,0  )
grey    = (192,192,192)

#----------------------------------------
# Misc
#----------------------------------------
#additionalTimeFor_pollAndWait  = 0.0           # Offset fuer die Wartezeit nach einer Stimulation
#messuredReadTimeFromModel      = 15            #Abtastung alle 15msec
#FailureValue                   = 0xFFFFFFFF
#calcParameterWaittime          = 0
#----------------------------------------
#Interface-Mappings
#----------------------------------------

#sti_RLS_Helligkeit d2010-05-31 raa2lr

sti_RLS_Helligkeit_dict = {
    "0"     :   [0  ,8      ],
    "1"     :   [0  ,16     ],
    "2"     :   [0  ,24     ],
    "3"     :   [0  ,32     ],
    "4"     :   [0  ,40     ],
    "5"     :   [0  ,48     ],
    "6"     :   [0  ,56     ],
    "7"     :   [0  ,64     ],
    "Fehler":   [255,1023   ],
    }


#Blinkmodi auf CAN d2010-05-31 wx82lr
Blink_status_reset_list = [
    'Blinkmodi_02.BM_ZV_auf'       ,
    'Blinkmodi_02.BM_ZV_zu'        ,
    'Blinkmodi_02.BM_DWA_Alarm'    ,
    'Blinkmodi_02.BM_Crash'        ,
    'Blinkmodi_02.BM_Panik'        ,
    'Blinkmodi_02.BM_Not_Bremsung' ,
    'Blinkmodi_02.BM_UGDO'         ,
    'Blinkmodi_02.BM_Warnblinken'  ,
    'Blinkmodi_02.BM_Taxi_Notalarm',
    'Blinkmodi_02.BM_Telematik'    ,
    'Blinkmodi_02.BM_links'        ,
    'Blinkmodi_02.BM_rechts'
    ]

#Diag Global Info
#Diagnostics Platform and LogicalLink Names
Platform_Name = 'ECUDiagnostics'
LogicalLink_Name = 'LL_AllUDSSyste'#'LL_CentrElectUDS'
BlindOut_DTCs=[ '0x906064','0x907510', '0x906164','0xd04088', '0xd60f96', '0xd6069b', '0xd61096', '0xd61496', '0xd60a96', '0xd61196', '0xd60e96', '0xd61b90', '0xd80487',  
'0x904811', '0xd61b92', '0x90aa4a', '0xd60996','0xd61296', '0xd05088', '0xd61396', '0xd60c96', '0x909054', '0xd60b96', '0xd77987', '0xd70387', '0x905970', '0x901511',
'0xda0987', '0xd80108', '0xd08088', '0xd70277', '0xd77087', '0xd61d87', '0xd93187', '0x909056', '0xd06088', '0x909050', '0xd41487', '0xd77587', '0xd77287', '0xd45987',
'0xd77787', '0xd07088', '0xda1f87', '0xd71087', '0xd77187', '0xd80608', '0xd73687', '0xda1e87', '0xd61c87', '0xd77887', '0xda2191', '0xd77487', '0xd77387', '0x907501','0xd41388',
'0x901513', '0xd60d96', '0x909052','0xda2687','0xd76683','0x904821', '0x901d12', '0x901713', '0xd41409','0x904813', '0x901613', '0x900d12','0x906212','0x907112',
'0xda2225','0x909008', '0x909014', '0xd70687', '0x909002', '0x909020', '0x905264', '0xda2251', '0xda224d','0xd78287','0x905564','0x902112','0xda2244','0xda2253',
'0xd42487', '0xd73087', '0x906228', '0x906226','0x901411', '0x905464', '0x904464', '0xd70187','0x901412','0x907b11','0x962a11','0x907471','0x907114','0x907116',
'0xc43387', '0x905664', '0x911411', '0x911311', '0xc42768', '0x905964','0xd70686','0x901611','0x905364','0x911022','0x911112','0x903964','0x911116','0xd41587','0x906222'] 
# keep the DTC code in hex as 6 bytes for Eg: BlindOut_DTCs=['0x112233']
# BlindOut_DTCs=[ ] 

#NM msg ids
sample_msg = '58B'



#CCP/XCP Global Info
#CCP/XCP Platform and LogicalLink Names
CCP_or_XCP_Platform_Name = 'XCP'

#PortConfigFile
Port_Config_File_Path = 'D:\Vikas\Pagani_series\CDNG_Experiment_Pagani\Pagani_BCM\XIL API EESPorts\EESPort\EESPort.portconfig'
