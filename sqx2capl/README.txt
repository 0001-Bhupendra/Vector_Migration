sqx2capl - dSPACE AutomationDesk sequences (.sqx) -> CANoe CAPL test modules (.can)
=================================================================================

WHAT IT DOES
  You give it .sqx files; it gives you one CAPL test module (.can) per file, plus the CAPL
  library, the signal table and the simulated system variables the modules need.
  Nothing is run against hardware by the tool itself.

REQUIREMENTS
  Windows, Python 3.10 or newer. No packages to install (standard library only).

START
  Double-click START_TOOL.bat            -> window
  python sqx2capl.py --cli               -> questions in the console
  python sqx2capl.py --project F244 --sqx-dir <folder with .sqx>
  python sqx2capl.py --list-blocks       -> dSPACE block types that are converted
  python sqx2capl.py --project F244 --set-mode HIL=REAL    (see "VT card" below)

WINDOW
  Convert tab   1 project   2 add .sqx files / a folder   3 output folder   [Convert]
                Then [Open report]. Read conversion_report.txt first.
  Bindings tab  system variable of each hardware / rest-bus / ECU-value label (see "VT card").

FOLDERS
  app/        the program (reader -> converter -> writer). Normally not touched.
  capl_lib/   the CAPL library that every generated module includes. Master copy; the tool
              copies it into each output folder.
  projects/   one folder per ECU project (F244 is the first):
                project.json     name, CANoe database names, I/O mode (SIM/REAL), source paths
                label_map.csv    every dSPACE label and what it is in CANoe (review it)
                bindings.csv     sim_target / real_target of every non-bus label
                dtc_table.csv    DTC name -> 3 byte code, copied from the dSPACE DTC table
                parameters.csv   ECU parameters CANoe cannot read (Wait_Param time, in ms)
                xcp_report.txt   ECU values (XCP) found / missing, labels without a source
  tools/      build_signal_map.py  prepares a project folder from the dSPACE files
  output/     result, one folder per project: lib/  generated/  tests/  conversion_report.txt

WHAT YOU GET (output/<project>/)
  tests/*.can                    one test module per .sqx (testcases TC_00 .. TC_99)
  lib/*.cin                      library, included by every module as ../lib/Lib_All.cin
  generated/Gen_Signals.cin      signal table of the project
  generated/Sysvars_<P>.vsysvar  simulated system variables (import into CANoe)
  conversion_report.txt          counts, unbound labels, missing values, notes per sequence

USE IN CANOE (first time)
  1. Databases: use the same DBC files as in dSPACE and give each one this database name
     (CANoe: Network > Databases > select > Name). Names come from project.json "db_names":
         F244_BH      1633724- F244_DBC_2025_10_31_BH_CAN.dbc
         F244_BODY    F244_DBC_2026_07_07_BODY_CAN.dbc
         F244_ACCESS  MODIFIED_F244_DBC_2024_10_04_ACCESS_CAN.dbc
     The generated code uses $F244_BODY::NFR_SPEED::NFR_Speed_FA etc. A different DBC version
     can be used if the messages/signals used by the tests exist in it: run
     tools/build_signal_map.py again to check.
  2. Import generated/Sysvars_<P>.vsysvar (system variables) while no hardware is bound.
  3. Add a test module per .can (CDD qualifier NBC in the F244 project). Keep the folder
     layout, the modules include ../lib/Lib_All.cin.
  4. Compile. NOT YET DONE for the F244 output: expect to fix small things on the first compile
     (symbol syntax $db::msg::sig, elcount() on array parameters, sysvar import format).

HOW A SEQUENCE BECOMES CAPL
  Preconditions -> TC_00;  each Capturing_Stimulation_And_Classification frame -> TC_01, TC_02, ...;
  Postconditions -> TC_99. A disabled dSPACE block stays in the .can as a comment.
  A label without a source on the project is written as a commented line with the reason.
  Anything the tool cannot convert becomes a FAILING step (so it can never pass unnoticed) and is
  counted as MANUAL in the report.

VT CARD: SIMULATED NOW, REAL LATER
  HIL I/O (terminals, hazard, glovebox light), rest-bus control (_Enable / _crc / _MsgCounter,
  Global enables) and ECU values (XCP) are CANoe system variables "Namespace::Name".
  bindings.csv holds two targets per label:
    sim_target   plain system variable, created by the .vsysvar file (used today)
    real_target  yours: the VT System channel / RBS control variable / XCP variable
  When the VT card is installed:
    1. Bindings tab (or bindings.csv): type the real_target of each HIL label, e.g. VT::I_S_TS.
       Save.
    2. Convert tab: set "VT card (HIL)" to REAL.  Convert again.
    3. No test is edited. A REAL label without a real_target is "not available" and the test
       reports it instead of talking to the wrong thing.
  The same applies to rest-bus control (CTL) and XCP.
  Switching at run time without converting again: CAPL call Gen_SetBindMode(BIND_HIL, 1);

DTC
  The converter writes the 3 byte code of the dSPACE DTC table (e.g. U1A2211 -> 0xDA2211) and the
  library requests DTCs with status mask 0x2F: active = status byte 0x2F, passive = 0x2E,
  anything else = "other". A DTC missing in dtc_table.csv is passed on as SAE name.

TIMES
  Wait_Param reads an ECU parameter in dSPACE. If it is not in the A2L, enter its value in
  parameters.csv (milliseconds). Without a value the step FAILS with a clear message.

NEW PROJECT (another ECU)
  1. Copy projects/F244 to projects/<NAME>; edit project.json (name, title, sources, profile:
     db_names, unavailable labels, aliases, library_labels, xcp candidates, lin_tokens).
  2. python tools/build_signal_map.py --project <NAME> --sqx-dir <folder with the .sqx>
     Review label_map.csv and xcp_report.txt.
  3. Convert as usual.

NEW BLOCK TYPE
  Add a function to app/block_catalog.py (CATALOG maps the dSPACE block type to it) and, if it needs
  a new CAPL helper, to capl_lib/. python sqx2capl.py --list-blocks shows what exists.

OPEN POINTS (F244)
  - CAPL output not compiled, not run in CANoe.
  - XCP names are guesses from the A2L (xcp_report.txt, section A): confirm.
  - p_F040_T_MaturationFault_BRAKE_FE3 is not in the A2L: enter the value in parameters.csv.
  - VT module / slot / channel wiring: bindings.csv real_target (VT card not available yet).
  - 14 dSPACE I/O items without an assignment; B13 / C18 pin swap (see hil_io pin master).
  - Pass criteria of the F244 sequences were copied from the F175 tests: validate them.
