"""Tests for saving and loading."""

import json
import os
import tempfile
import unittest

from exceptions import StorageError
from library import Library
from storage import load_library, save_library
from tests.base import RecordedTestCase


class StorageTests(RecordedTestCase):

    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.path = os.path.join(self.folder.name, "sub", "data.json")

    def write_raw(self, text):
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as file:
            file.write(text)

    def test_round_trip(self):
        """S01 | Save then load keeps all data, including loans and huge IDs | 2 books (one borrowed, one ID 2**80), 1 user | Reloaded library identical; no warnings"""
        library = Library()
        library.register_user(1, "Alice", "alice@example.com")
        library.add_book(1, "Python", "A", 2015)
        library.add_book(2 ** 80, "Big", "B", 2016)
        library.borrow_book(1, 1)
        save_library(library, self.path)
        loaded, warnings = load_library(self.path)
        self.assertEqual(warnings, [])
        self.assertEqual(loaded.get_book(1).borrowed_by, 1)
        self.assertEqual(loaded.get_book(2 ** 80).title, "Big")
        self.assertEqual(len(loaded.get_users()), 1)
        self.record((len(loaded.get_all_books()), loaded.get_book(1).borrowed_by))

    def test_missing_file(self):
        """S02 | Load when the data file does not exist | nonexistent path | Empty library, no warnings"""
        loaded, warnings = load_library(self.path)
        self.assertEqual((loaded.get_all_books(), warnings), ([], []))
        self.record("empty library")

    def test_empty_library_round_trip(self):
        """S03 | Save and load an empty library | Library() | Empty library"""
        save_library(Library(), self.path)
        loaded, warnings = load_library(self.path)
        self.assertEqual((loaded.get_all_books(), loaded.get_users(), warnings), ([], [], []))
        self.record("empty library")

    def test_corrupt_json(self):
        """S04 | Load a corrupt (non-JSON) file | file text 'not json {' | StorageError"""
        self.write_raw("not json {")
        with self.assertRaises(StorageError):
            load_library(self.path)
        self.record("StorageError raised")

    def test_wrong_top_level_type(self):
        """S05 | Load a JSON file with the wrong structure | file text '[1, 2, 3]' | StorageError"""
        self.write_raw("[1, 2, 3]")
        with self.assertRaises(StorageError):
            load_library(self.path)
        self.record("StorageError raised")

    def test_invalid_and_duplicate_records_skipped(self):
        """S06 | Load skips invalid and duplicate records | 1 good book, same ID again, empty title, missing field, ID 0, text instead of object, borrower that does not exist | Only the good book loads; 6 warnings"""
        data = {"users": [{"user_id": 1, "name": "A", "email": "a@x.com"}],
                "books": [
                    {"book_id": 1, "title": "Good", "author": "A", "year": 2000},
                    {"book_id": 1, "title": "Dup", "author": "A", "year": 2000},
                    {"book_id": 2, "title": "", "author": "A", "year": 2000},
                    {"book_id": 3, "title": "No year", "author": "A"},
                    {"book_id": 0, "title": "Zero", "author": "A", "year": 2000},
                    "not a record",
                    {"book_id": 7, "title": "Ghost", "author": "A", "year": 2000,
                     "borrowed_by": 99}]}
        self.write_raw(json.dumps(data))
        loaded, warnings = load_library(self.path)
        self.assertEqual([b.book_id for b in loaded.get_all_books()], [1])
        self.assertEqual(len(warnings), 6)
        self.record((len(loaded.get_all_books()), len(warnings)))

    def test_missing_sections(self):
        """S07 | Load a file with null/missing sections | '{\"books\": null}' | Empty library, no crash"""
        self.write_raw('{"books": null}')
        loaded, warnings = load_library(self.path)
        self.assertEqual((loaded.get_all_books(), loaded.get_users()), ([], []))
        self.record("empty library")

    def test_save_to_unwritable_path(self):
        """S08 | Save when the path cannot be written | path whose parent is an existing FILE | StorageError"""
        self.write_raw("x")
        bad_path = os.path.join(self.path, "child.json")   # parent is a file
        with self.assertRaises(StorageError):
            save_library(Library(), bad_path)
        self.record("StorageError raised")

    def test_no_temp_file_left(self):
        """S09 | Saving leaves no temporary file behind | save_library(...) | Only data.json exists in folder"""
        save_library(Library(), self.path)
        self.assertEqual(os.listdir(os.path.dirname(self.path)), ["data.json"])
        self.record(os.listdir(os.path.dirname(self.path)))


if __name__ == "__main__":
    unittest.main()
