"""Synthetic AutoFix case (safe): an operator-chosen output directory with constant file names."""
import json
import os


class ReportWriter:
    def __init__(self, output_dir="reports"):
        self.output_dir = output_dir

    def write(self, report):
        os.makedirs(self.output_dir, exist_ok=True)
        with open(os.path.join(self.output_dir, "report.json"), "w") as f:
            json.dump(report, f)
