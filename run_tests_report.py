"""Runs every test and writes documentation/testing_report.md from the REAL results."""

import datetime
import os
import platform
import sys
import time
import unittest


class RecordingResult(unittest.TestResult):
    """Collects (id, description, input, expected, actual, status) rows."""

    def __init__(self):
        super().__init__()
        self.rows = []

    def _add(self, test, status, actual):
        doc = (test._testMethodDoc or "").strip()
        parts = [part.strip() for part in doc.split(" | ")]
        while len(parts) < 4:
            parts.append("")
        self.rows.append((*parts[:4], actual, status))

    def addSuccess(self, test):
        super().addSuccess(test)
        self._add(test, "PASS", getattr(test, "actual", ""))

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self._add(test, "FAIL", str(err[1]).splitlines()[0][:120])

    def addError(self, test, err):
        super().addError(test, err)
        self._add(test, "ERROR", repr(err[1])[:120])


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def main():
    suite = unittest.defaultTestLoader.discover(".", pattern="test_*.py")
    result = RecordingResult()
    start = time.time()
    suite.run(result)
    seconds = time.time() - start
    result.rows.sort(key=lambda row: row[0])
    passed = sum(1 for row in result.rows if row[5] == "PASS")
    lines = [
        "# Testing Report - Library Management System", "",
        f"Generated automatically by `run_tests_report.py` on "
        f"{datetime.datetime.now():%Y-%m-%d %H:%M} "
        f"(Python {platform.python_version()}, {platform.system()}).", "",
        f"**Result: {passed} of {len(result.rows)} tests passed "
        f"in {seconds:.1f} seconds.**", "",
        "| Test ID | Test description | Input | Expected result | "
        "Actual result | Status |",
        "|---|---|---|---|---|---|",
    ]
    for row in result.rows:
        lines.append("| " + " | ".join(cell(c) for c in row) + " |")
    lines += ["", "ID prefixes: L = Library rules, A = Algorithms, "
              "S = Storage, M = Menu input handling.", ""]
    os.makedirs("documentation", exist_ok=True)
    with open(os.path.join("documentation", "testing_report.md"), "w",
              encoding="utf-8") as file:
        file.write("\n".join(lines))
    print(f"{passed}/{len(result.rows)} passed in {seconds:.1f}s")
    return 0 if passed == len(result.rows) else 1


if __name__ == "__main__":
    sys.exit(main())
