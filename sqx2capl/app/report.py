"""
report.py - what happened during the conversion.

For every sequence we count and list:
  converted   statements that were generated normally
  disabled    source blocks with EnableMode="False" (skipped, kept as a comment in the .can)
  commented   statements switched off because a label has no source on this project
  manual      things the tool cannot convert (flow control, unknown block types, bad values).
              The .can gets a FAILING test step there, so it can never pass by accident.
  notes       assumptions the reader should know about

The report is printed and written to conversion_report.txt next to the generated files.
"""


class SequenceReport:
    def __init__(self, title, source_file):
        self.title = title
        self.source_file = source_file
        self.converted_count = 0
        self.disabled_items = []
        self.commented_items = []   # (statement, reason)
        self.manual_items = []
        self.notes = []

    # called by the converter / catalog
    def converted(self):
        self.converted_count += 1

    def disabled(self, text):
        self.disabled_items.append(text)

    def commented(self, text, reason):
        self.commented_items.append((text, reason))

    def manual(self, text):
        self.manual_items.append(text)

    def note(self, text):
        if text not in self.notes:
            self.notes.append(text)

    def render(self):
        out = [f"{self.title}  ({self.source_file})",
               f"  converted statements : {self.converted_count}",
               f"  disabled in source   : {len(self.disabled_items)}",
               f"  commented out        : {len(self.commented_items)}",
               f"  MANUAL (not converted): {len(self.manual_items)}"]
        if self.commented_items:
            out.append("  -- commented out (label has no source on this project), by reason:")
            by_reason = {}
            for _, reason in self.commented_items:
                by_reason[reason] = by_reason.get(reason, 0) + 1
            out += [f"     {n:3d} x  {reason}" for reason, n in by_reason.items()]
            out.append("     (every place is marked in the .can; search for the project name + 'not found')")
        if self.manual_items:
            out.append("  -- MANUAL work needed:")
            out += [f"     {m}" for m in self.manual_items]
        if self.notes:
            out.append("  -- notes:")
            out += [f"     {n}" for n in self.notes]
        return "\n".join(out)
