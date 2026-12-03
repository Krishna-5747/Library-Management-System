"""Tests for menu input handling (input() is replaced by scripted answers)."""

import io
import os
import tempfile
from contextlib import redirect_stdout
from unittest.mock import patch

import main
from library import Library
from storage import load_library
from tests.base import RecordedTestCase


def run_with_input(answers, function, *args):
    """Run function while input() returns the scripted answers."""
    output = io.StringIO()
    with patch("builtins.input", side_effect=answers), redirect_stdout(output):
        result = function(*args)
    return result, output.getvalue()


class InputTests(RecordedTestCase):

    def test_read_int_rejects_bad_then_accepts(self):
        """M01 | read_int re-asks after invalid input | answers: 'abc', '', '1.5', '-3', '5' with minimum 1 | Returns 5 after 4 error messages"""
        result, output = run_with_input(["abc", "", "1.5", "-3", "5"], main.read_int, "n: ", 1)
        self.assertEqual(result, 5)
        self.assertEqual(output.count("Please enter") + output.count("must be at least"), 4)
        self.record(result)

    def test_read_int_accepts_huge_number(self):
        """M02 | read_int accepts a number larger than 64 bits | answer: 2**70 as text | Returns 2**70"""
        result, _ = run_with_input([str(2 ** 70)], main.read_int, "n: ", 1)
        self.assertEqual(result, 2 ** 70)
        self.record(result)

    def test_read_text_rejects_blank(self):
        """M03 | read_text re-asks after blank input | answers: '', '   ', 'Hello' | Returns 'Hello'"""
        result, _ = run_with_input(["", "   ", "Hello"], main.read_text, "t: ")
        self.assertEqual(result, "Hello")
        self.record(result)

    def test_full_session_through_menu(self):
        """M04 | Full menu session: add, duplicate add, bad option, borrow, double borrow, return, bad return, exit | scripted answers | Errors shown, no crash, data saved and reloadable"""
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        path = os.path.join(folder.name, "data.json")
        library = Library()
        answers = [
            "8", "1", "Alice", "alice@example.com",       # register user
            "1", "1", "Python", "Smith", "2015",           # add book
            "1", "1", "Dup", "Smith", "2015",              # duplicate ID
            "abc", "99",                                   # bad menu choices
            "10", "1", "1",                                # borrow
            "10", "1", "1",                                # borrow again
            "11", "1",                                     # return
            "11", "1",                                     # return again
            "0",                                           # exit
        ]
        _, output = run_with_input(answers, main.LibraryApp(library, path).run)
        self.assertIn("Book ID 1 already exists", output)
        self.assertIn("already borrowed", output)
        self.assertIn("was not borrowed", output)
        self.assertIn("Please enter a whole number", output)
        self.assertIn("Goodbye", output)
        loaded, warnings = load_library(path)
        self.assertEqual((len(loaded.get_all_books()), len(loaded.get_users())), (1, 1))
        self.record("3 library errors shown; saved 1 book + 1 user")

    def test_end_of_input_saves(self):
        """M05 | Input stream closes unexpectedly (EOF) | add a user then EOF | Program saves and exits without crashing"""
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        path = os.path.join(folder.name, "data.json")
        library = Library()
        answers = ["8", "1", "Alice", "alice@example.com"]   # then input() raises StopIteration
        output = io.StringIO()

        def fake_input(prompt=""):
            if not answers:
                raise EOFError
            return answers.pop(0)

        with patch("builtins.input", side_effect=fake_input), redirect_stdout(output):
            main.LibraryApp(library, path).run()
        loaded, _ = load_library(path)
        self.assertEqual(len(loaded.get_users()), 1)
        self.record("saved and exited")
