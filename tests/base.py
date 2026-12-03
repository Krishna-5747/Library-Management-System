"""Shared test base class that lets each test record its actual result."""

import unittest


class RecordedTestCase(unittest.TestCase):
    """Tests call self.record(value) so the report can show actual output."""

    actual = "All assertions passed"

    def record(self, value):
        self.actual = repr(value)
