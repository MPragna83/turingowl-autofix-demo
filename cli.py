"""Synthetic AutoFix case (safe): the command line chooses where reports are written."""
import argparse

from reports.writer import ReportWriter


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="reports")
    args = parser.parse_args()
    ReportWriter(output_dir=args.out).write({"ok": True})


if __name__ == "__main__":
    main()
