"""
sqx2capl - convert dSPACE AutomationDesk sequences (.sqx) to CANoe CAPL test modules.

    python sqx2capl.py              opens the window
    python sqx2capl.py --cli        asks the questions in the console
    python sqx2capl.py --project F244 --sqx-dir <folder>      command line, see: python sqx2capl.py --help

Read README.txt first.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "app"))


def main():
    args = sys.argv[1:]
    if args and args != ["--gui"]:
        from cli import main as cli_main
        return cli_main([a for a in args if a != "--cli"])
    from gui import main as gui_main
    gui_main()
    return 0


if __name__ == "__main__":
    sys.exit(main())
