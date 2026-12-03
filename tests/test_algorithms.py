"""Tests for the hand-written algorithms."""

import random

from algorithms import binary_search, bubble_sort, linear_search, merge_sort
from tests.base import RecordedTestCase

BIG = 2 ** 70   # bigger than 64 bits


class LinearSearchTests(RecordedTestCase):

    def test_found_and_not_found(self):
        """A01 | Linear search: found, several matches, not found | [5, 3, 5, 9] looking for 5, then 7 | [5, 5] then []"""
        data = [5, 3, 5, 9]
        self.assertEqual(linear_search(data, lambda x: x == 5), [5, 5])
        self.assertEqual(linear_search(data, lambda x: x == 7), [])
        self.record("[5, 5] and []")

    def test_empty(self):
        """A02 | Linear search on an empty list | [] looking for 1 | []"""
        self.assertEqual(linear_search([], lambda x: x == 1), [])
        self.record([])

    def test_all_zeros(self):
        """A03 | Linear search on a list of only zeros | [0, 0, 0] looking for 0 | [0, 0, 0]"""
        self.assertEqual(linear_search([0, 0, 0], lambda x: x == 0), [0, 0, 0])
        self.record([0, 0, 0])


class BinarySearchTests(RecordedTestCase):

    def test_found_first_last_middle(self):
        """A04 | Binary search finds first, middle and last items | [1, 3, 5, 7, 9] looking for 1, 5, 9 | Indexes 0, 2, 4"""
        data = [1, 3, 5, 7, 9]
        result = [binary_search(data, v) for v in (1, 5, 9)]
        self.assertEqual(result, [0, 2, 4])
        self.record(result)

    def test_not_found(self):
        """A05 | Binary search for missing values (below, between, above) | [1, 3, 5, 7, 9] looking for 0, 4, 10 | -1 each time"""
        data = [1, 3, 5, 7, 9]
        result = [binary_search(data, v) for v in (0, 4, 10)]
        self.assertEqual(result, [-1, -1, -1])
        self.record(result)

    def test_empty_and_single(self):
        """A06 | Binary search on empty and single-item lists | [] for 1; [4] for 4; [4] for 5 | -1, 0, -1"""
        result = [binary_search([], 1), binary_search([4], 4), binary_search([4], 5)]
        self.assertEqual(result, [-1, 0, -1])
        self.record(result)

    def test_duplicates_return_first(self):
        """A07 | Binary search returns the FIRST duplicate | [1, 2, 2, 2, 2, 3] looking for 2 | Index 1"""
        self.assertEqual(binary_search([1, 2, 2, 2, 2, 3], 2), 1)
        self.record(1)

    def test_with_key_function(self):
        """A08 | Binary search using a key function | [('a', 1), ('b', 2), ('c', 3)] key=item[1], target 3 | Index 2"""
        data = [("a", 1), ("b", 2), ("c", 3)]
        self.assertEqual(binary_search(data, 3, key=lambda x: x[1]), 2)
        self.record(2)

    def test_big_integers(self):
        """A09 | Binary search with integers larger than 64 bits | [BIG-1, BIG, BIG+1] looking for 2**70 | Index 1"""
        self.assertEqual(binary_search([BIG - 1, BIG, BIG + 1], BIG), 1)
        self.record(1)


class MergeSortTests(RecordedTestCase):

    def test_empty_and_single(self):
        """A10 | Merge sort on empty and single-item lists | [] and [7] | [] and [7]"""
        self.assertEqual(merge_sort([]), [])
        self.assertEqual(merge_sort([7]), [7])
        self.record("[] and [7]")

    def test_normal_sorted_reversed(self):
        """A11 | Merge sort: unsorted, already sorted, reversed | [5, 2, 9, 1], [1, 2, 3], [3, 2, 1] | [1, 2, 5, 9], [1, 2, 3], [1, 2, 3]"""
        result = (merge_sort([5, 2, 9, 1]), merge_sort([1, 2, 3]), merge_sort([3, 2, 1]))
        self.assertEqual(result, ([1, 2, 5, 9], [1, 2, 3], [1, 2, 3]))
        self.record(result)

    def test_duplicates_negatives_zeros(self):
        """A12 | Merge sort with duplicates, negatives and all-zero lists | [3, -1, 3, 0, -1] and [0, 0, 0, 0] | [-1, -1, 0, 3, 3] and [0, 0, 0, 0]"""
        self.assertEqual(merge_sort([3, -1, 3, 0, -1]), [-1, -1, 0, 3, 3])
        self.assertEqual(merge_sort([0, 0, 0, 0]), [0, 0, 0, 0])
        self.record("correct")

    def test_stability(self):
        """A13 | Merge sort is stable | [('b',1), ('a',1), ('c',0)] sorted by number | [('c',0), ('b',1), ('a',1)]"""
        data = [("b", 1), ("a", 1), ("c", 0)]
        result = merge_sort(data, key=lambda x: x[1])
        self.assertEqual(result, [("c", 0), ("b", 1), ("a", 1)])
        self.record(result)

    def test_does_not_change_input(self):
        """A14 | Merge sort leaves the original list unchanged | data = [3, 1, 2] | data still [3, 1, 2]; result [1, 2, 3]"""
        data = [3, 1, 2]
        result = merge_sort(data)
        self.assertEqual(data, [3, 1, 2])
        self.assertEqual(result, [1, 2, 3])
        self.record((data, result))

    def test_big_integers(self):
        """A15 | Merge sort with integers larger than 64 bits | [2**70, -2**70, 2**64, 0, 2**100] | [-2**70, 0, 2**64, 2**70, 2**100]"""
        data = [2 ** 70, -2 ** 70, 2 ** 64, 0, 2 ** 100]
        self.assertEqual(merge_sort(data), sorted(data))
        self.record(merge_sort(data))

    def test_matches_builtin_on_random_data(self):
        """A16 | Merge sort agrees with Python's sorted() on random data | 1,000 random ints, 5 different seeds | Identical results"""
        for seed in range(5):
            rng = random.Random(seed)
            data = [rng.randint(-500, 500) for _ in range(1000)]
            self.assertEqual(merge_sort(data), sorted(data))
        self.record("5/5 seeds identical")

    def test_one_million_values(self):
        """A17 | Merge sort and binary search on 1,000,000 values | 1,000,000 random ints (seed 1); search 3 present values and 1 absent | Sorted ascending; each search correct"""
        rng = random.Random(1)
        data = [rng.randint(0, 10 ** 9) for _ in range(1_000_000)]
        ordered = merge_sort(data)
        self.assertEqual(len(ordered), 1_000_000)
        self.assertTrue(all(ordered[i] <= ordered[i + 1]
                            for i in range(len(ordered) - 1)))
        for present in (data[0], data[500_000], data[-1]):
            self.assertEqual(ordered[binary_search(ordered, present)], present)
        self.assertEqual(binary_search(ordered, -1), -1)
        self.record("1,000,000 sorted; searches correct")

    def test_one_million_big_integers(self):
        """A18 | Merge sort on 100,000 integers larger than 64 bits | 100,000 random ints between 2**64 and 2**128 | Sorted ascending"""
        rng = random.Random(2)
        data = [rng.randint(2 ** 64, 2 ** 128) for _ in range(100_000)]
        ordered = merge_sort(data)
        self.assertTrue(all(ordered[i] <= ordered[i + 1]
                            for i in range(len(ordered) - 1)))
        self.assertTrue(all(value > 2 ** 64 - 1 for value in ordered))
        self.record("100,000 big ints sorted")


class BubbleSortTests(RecordedTestCase):

    def test_bubble_sort(self):
        """A19 | Bubble sort (comparison only): normal, empty, sorted, duplicates | [4, 2, 9, 2], [], [1, 2, 3] | [2, 2, 4, 9], [], [1, 2, 3]"""
        result = (bubble_sort([4, 2, 9, 2]), bubble_sort([]), bubble_sort([1, 2, 3]))
        self.assertEqual(result, ([2, 2, 4, 9], [], [1, 2, 3]))
        self.record(result)
