"""
gui.py - the window of sqx2capl.

  Tab "Convert"   1 choose the project   2 add the .sqx files   3 choose the output folder   [Convert]
  Tab "Bindings"  which CANoe system variable each hardware / rest-bus / XCP label uses
                  (double-click a row to type the real target once the VT card exists)

All real work is done by packager.build_package(); this file only collects the inputs.
"""

import os
import queue
import threading
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

import bindings
from packager import DEFAULT_OUT, TOOL_ROOT, build_package, refresh_bindings
from project import find_projects

PROJECTS_DIR = TOOL_ROOT / "projects"
LOG_BG, LOG_FG = "#1e1e1e", "#d4d4d4"
GREEN = "#2e7d32"


def open_path(path):
    """Open a file or folder with the Windows default program."""
    try:
        os.startfile(str(path))                     # noqa: S606 - path comes from our own folders
    except (OSError, AttributeError) as e:
        messagebox.showerror("Cannot open", f"{path}\n\n{e}")


class ConvertTab(ttk.Frame):
    """Steps 1-3 and the log."""

    def __init__(self, master, app):
        super().__init__(master, padding=8)
        self.app = app
        self.files = []
        self.out_var = tk.StringVar(value=str(DEFAULT_OUT))
        self.log_queue = queue.Queue()
        self.mode_vars = {}
        self._build()
        self.after(100, self._drain_log)

    # ---- layout ------------------------------------------------------------------
    def _build(self):
        box = ttk.LabelFrame(self, text=" 1. Project ", padding=8)
        box.pack(fill="x")
        self.project_box = ttk.Combobox(box, state="readonly", width=60)
        self.project_box.grid(row=0, column=0, columnspan=4, sticky="we")
        self.project_box.bind("<<ComboboxSelected>>", lambda _e: self.app.select_project(self.project_box.current()))
        ttk.Button(box, text="Open project folder", command=self.app.open_project_folder).grid(row=0, column=4, padx=6)
        ttk.Label(box, text="I/O targets:").grid(row=1, column=0, sticky="w", pady=(6, 0))
        names = {"HIL": "VT card (HIL)", "CTL": "Rest-bus control", "XCP": "ECU values (XCP)"}
        for col, kind in enumerate(bindings.MODE_NAMES, start=1):
            frame = ttk.Frame(box)
            frame.grid(row=1, column=col, sticky="w", pady=(6, 0), padx=(0, 10))
            ttk.Label(frame, text=names[kind] + " ").pack(side="left")
            var = tk.StringVar(value="SIM")
            ttk.Combobox(frame, textvariable=var, values=("SIM", "REAL"), state="readonly", width=6).pack(side="left")
            var.trace_add("write", lambda *_a, k=kind, v=var: self.app.set_mode(k, v.get()))
            self.mode_vars[kind] = var
        ttk.Label(box, foreground="#666",
                  text="SIM = plain system variables (no hardware).  REAL = the real_target of the Bindings tab."
                  ).grid(row=2, column=0, columnspan=5, sticky="w", pady=(4, 0))

        box = ttk.LabelFrame(self, text=" 2. dSPACE sequences (.sqx) ", padding=8)
        box.pack(fill="both", expand=True, pady=6)
        self.listbox = tk.Listbox(box, height=7, selectmode="extended")
        self.listbox.grid(row=0, column=0, rowspan=4, sticky="nsew")
        scroll = ttk.Scrollbar(box, command=self.listbox.yview)
        scroll.grid(row=0, column=1, rowspan=4, sticky="ns")
        self.listbox.config(yscrollcommand=scroll.set)
        for row, (text, cmd) in enumerate((("Add files...", self._add_files), ("Add folder...", self._add_folder),
                                            ("Remove selected", self._remove), ("Clear", self._clear))):
            ttk.Button(box, text=text, command=cmd).grid(row=row, column=2, sticky="we", padx=6, pady=1)
        box.columnconfigure(0, weight=1)
        box.rowconfigure(0, weight=1)
        self.count_label = ttk.Label(box, text="0 files")
        self.count_label.grid(row=4, column=0, sticky="w")

        box = ttk.LabelFrame(self, text=" 3. Output folder ", padding=8)
        box.pack(fill="x")
        ttk.Entry(box, textvariable=self.out_var).pack(side="left", fill="x", expand=True)
        ttk.Button(box, text="Browse...", command=self._browse_out).pack(side="left", padx=6)

        self.log = tk.Text(self, height=9, bg=LOG_BG, fg=LOG_FG, insertbackground=LOG_FG, wrap="none")
        self.log.pack(fill="both", expand=True, pady=6)
        buttons = ttk.Frame(self)
        buttons.pack(fill="x")
        self.run_button = tk.Button(buttons, text="Convert", bg=GREEN, fg="white", font=("Segoe UI", 11, "bold"),
                                    command=self._convert)
        self.run_button.pack(side="left", fill="x", expand=True, ipady=4)
        ttk.Button(buttons, text="Open output folder", command=self._open_output).pack(side="left", padx=(6, 0))
        ttk.Button(buttons, text="Open report", command=self._open_report).pack(side="left", padx=(6, 0))

    # ---- project -----------------------------------------------------------------
    def show_project(self, projects, index):
        self.project_box["values"] = [f"{p.name}  -  {p.title}" for p in projects]
        if projects:
            self.project_box.current(index)
            for kind, var in self.mode_vars.items():
                var.set(projects[index].modes[kind])

    # ---- files -------------------------------------------------------------------
    def _refresh_list(self):
        self.listbox.delete(0, "end")
        for f in self.files:
            self.listbox.insert("end", f.name)
        self.count_label.config(text=f"{len(self.files)} file(s)")

    def _add(self, paths):
        for p in paths:
            if p not in self.files:
                self.files.append(p)
        self._refresh_list()

    def _add_files(self):
        chosen = filedialog.askopenfilenames(title="Select .sqx files", filetypes=[("AutomationDesk sequence", "*.sqx")])
        self._add([Path(p) for p in chosen])

    def _add_folder(self):
        folder = filedialog.askdirectory(title="Folder with .sqx files")
        if folder:
            found = sorted(Path(folder).glob("*.sqx"))
            if not found:
                messagebox.showinfo("No files", "This folder has no .sqx files.")
            self._add(found)

    def _remove(self):
        for index in reversed(self.listbox.curselection()):
            del self.files[index]
        self._refresh_list()

    def _clear(self):
        self.files = []
        self._refresh_list()

    def _browse_out(self):
        folder = filedialog.askdirectory(title="Output folder")
        if folder:
            self.out_var.set(os.path.abspath(folder))

    # ---- run ---------------------------------------------------------------------
    def _write_log(self, text):
        self.log_queue.put(text)

    def _drain_log(self):
        while not self.log_queue.empty():
            line = self.log_queue.get()
            if line is None:                          # sentinel: the worker thread has finished
                self.run_button.config(state="normal", text="Convert")
                continue
            self.log.insert("end", line + "\n")
            self.log.see("end")
        self.after(100, self._drain_log)

    def _convert(self):
        project = self.app.project
        if project is None:
            messagebox.showerror("No project", "Choose a project first (folder projects/<NAME> with project.json).")
            return
        if not self.files:
            messagebox.showerror("No files", "Add at least one .sqx file (step 2).")
            return
        missing = [f.name for f in self.files if not f.is_file()]
        if missing:
            messagebox.showerror("Missing files", "These files do not exist:\n" + "\n".join(missing))
            return
        if not project.label_map.is_file():
            messagebox.showerror("Project not prepared",
                                 f"{project.label_map} is missing.\nRun tools/build_signal_map.py for this project first.")
            return
        out = self.out_var.get().strip()
        if not out:
            messagebox.showerror("No output folder", "Choose an output folder (step 3).")
            return

        self.run_button.config(state="disabled", text="Converting...")
        self.log.delete("1.0", "end")
        threading.Thread(target=self._work, args=(project, list(self.files), Path(out)), daemon=True).start()

    def _work(self, project, files, out):
        try:
            result = build_package(project, files, out, self._write_log)
            self._write_log("")
            self._write_log(f"Done. {len(result.tests)} test module(s). Details: conversion_report.txt")
        except Exception as e:                       # show every failure in the window
            self._write_log(f"ERROR: {e}")
        finally:
            self.log_queue.put(None)

    def _output_dir(self):
        project = self.app.project
        return Path(self.out_var.get()) / project.name if project else None

    def _open_output(self):
        target = self._output_dir()
        if target and target.is_dir():
            open_path(target)
        else:
            messagebox.showinfo("Nothing yet", "Run Convert first.")

    def _open_report(self):
        target = self._output_dir()
        report = target / "conversion_report.txt" if target else None
        if report and report.is_file():
            open_path(report)
        else:
            messagebox.showinfo("Nothing yet", "Run Convert first.")


class BindingsTab(ttk.Frame):
    """Table of bindings.csv: double-click a row to edit its real target."""

    COLUMNS = (("label", 300), ("kind", 60), ("sim_target", 200), ("real_target", 220), ("hint", 260))

    def __init__(self, master, app):
        super().__init__(master, padding=8)
        self.app = app
        self.rows = []
        self.summary = tk.StringVar()

        ttk.Label(self, foreground="#444", wraplength=900, justify="left",
                  text="real_target = the CANoe system variable that replaces the simulated one once the hardware "
                       "exists, e.g. VT::I_S_TS (VT card), RBS::NFR_SPEED_Enable (rest-bus), XCP::MCore_VF506_EngineSts. "
                       "Double-click a row to edit; leave empty = not bound yet. Then set the kind to REAL on the "
                       "Convert tab and convert again.").pack(anchor="w")
        self.tree = ttk.Treeview(self, columns=[c for c, _ in self.COLUMNS], show="headings", height=16)
        for name, width in self.COLUMNS:
            self.tree.heading(name, text=name)
            self.tree.column(name, width=width, anchor="w")
        self.tree.pack(fill="both", expand=True, pady=6)
        self.tree.bind("<Double-1>", self._edit)
        ttk.Label(self, textvariable=self.summary).pack(anchor="w")
        buttons = ttk.Frame(self)
        buttons.pack(fill="x", pady=(6, 0))
        tk.Button(buttons, text="Save bindings", bg=GREEN, fg="white", font=("Segoe UI", 10, "bold"),
                  command=self.save).pack(side="left", fill="x", expand=True, ipady=2)
        ttk.Button(buttons, text="Open parameters.csv", command=lambda: self._open("parameters")).pack(side="left", padx=6)
        ttk.Button(buttons, text="Open xcp_report.txt", command=lambda: self._open("xcp_report")).pack(side="left")

    def load(self):
        project = self.app.project
        self.tree.delete(*self.tree.get_children())
        self.rows = []
        if project is None or not project.label_map.is_file():
            self.summary.set("Project not prepared: run tools/build_signal_map.py first.")
            return
        _labels, self.rows = refresh_bindings(project)
        for i, row in enumerate(self.rows):
            self.tree.insert("", "end", iid=str(i), values=[row[c] for c, _ in self.COLUMNS])
        self._update_summary()

    def _update_summary(self):
        parts = [f"{name}: {bound}/{total} bound ({mode})"
                 for name, (total, bound, mode) in bindings.summary(self.rows, self.app.project.modes).items()]
        self.summary.set("   ".join(parts))

    def _edit(self, event):
        item = self.tree.identify_row(event.y)
        if not item:
            return
        row = self.rows[int(item)]
        dialog = _TargetDialog(self, row["label"], row["real_target"])
        self.wait_window(dialog)
        if dialog.result is None:
            return
        problem = bindings.check_target(dialog.result)
        if problem:
            messagebox.showerror("Invalid target", problem)
            return
        row["real_target"] = dialog.result.strip()
        self.tree.item(item, values=[row[c] for c, _ in self.COLUMNS])
        self._update_summary()

    def save(self):
        if self.app.project and self.rows:
            bindings.save(self.app.project.bindings, self.rows)
            messagebox.showinfo("Saved", f"{self.app.project.bindings.name} saved.\nConvert again to apply it.")

    def _open(self, which):
        project = self.app.project
        path = getattr(project, which) if project else None
        if path and path.is_file():
            open_path(path)
        else:
            messagebox.showinfo("Not found", "File does not exist yet. Run Convert once.")


class _TargetDialog(tk.Toplevel):
    def __init__(self, master, label, current):
        super().__init__(master)
        self.title("Real target")
        self.result = None
        self.transient(master)
        self.grab_set()
        ttk.Label(self, text=label, font=("Segoe UI", 10, "bold")).pack(padx=10, pady=(10, 2), anchor="w")
        ttk.Label(self, text="Namespace::Variable   (empty = not bound)").pack(padx=10, anchor="w")
        self.var = tk.StringVar(value=current)
        entry = ttk.Entry(self, textvariable=self.var, width=60)
        entry.pack(padx=10, pady=6)
        entry.focus_set()
        entry.bind("<Return>", lambda _e: self._ok())
        row = ttk.Frame(self)
        row.pack(pady=(0, 10))
        ttk.Button(row, text="OK", command=self._ok).pack(side="left", padx=4)
        ttk.Button(row, text="Cancel", command=self.destroy).pack(side="left", padx=4)

    def _ok(self):
        self.result = self.var.get()
        self.destroy()


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("sqx2capl - dSPACE sequences to CAPL test modules")
        self.geometry("980x720")
        self.projects = find_projects(PROJECTS_DIR)
        self.project = None

        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True)
        self.convert_tab = ConvertTab(notebook, self)
        self.bindings_tab = BindingsTab(notebook, self)
        notebook.add(self.convert_tab, text="Convert")
        notebook.add(self.bindings_tab, text="Bindings")

        if self.projects:
            self.select_project(0)
        else:
            messagebox.showwarning("No project", f"No project found in {PROJECTS_DIR}")

    def select_project(self, index):
        self.project = self.projects[index]
        self.convert_tab.show_project(self.projects, index)
        self.bindings_tab.load()

    def set_mode(self, kind, mode):
        if self.project and self.project.modes.get(kind) != mode:
            self.project.set_mode(kind, mode)
            if self.bindings_tab.rows:
                self.bindings_tab._update_summary()

    def open_project_folder(self):
        if self.project:
            open_path(self.project.folder)


def main():
    App().mainloop()


if __name__ == "__main__":
    main()
