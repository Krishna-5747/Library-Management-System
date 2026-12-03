"""Hand-written search and sort algorithms used by the library.

Every algorithm here is written from scratch (no sorted(), list.sort(),
bisect or similar helpers) so the logic can be explained line by line.
"""


def _identity(value):
    """Default key function: use the item itself for comparisons."""
    return value


def linear_search(items, is_match):
    """Return every item for which is_match(item) is True.

    Works on UNSORTED data because it simply checks each item in turn.
    Time: O(n) in every case, because the whole list is always scanned
    (we collect all matches, so there is no early exit).
    """
    matches = []
    for item in items:
        if is_match(item):
            matches.append(item)
    return matches


def binary_search(sorted_items, target, key=_identity):
    """Return the index of the FIRST item whose key equals target, or -1.

    PRECONDITION: sorted_items must already be sorted by key (ascending).
    Each loop halves the search range. When we find a match we keep
    searching the left half, so duplicates return their first position.
    Time: O(log n) (best case is also log n because we always look left).
    """
    low = 0
    high = len(sorted_items) - 1
    first_match = -1
    while low <= high:
        middle = (low + high) // 2
        middle_key = key(sorted_items[middle])
        if middle_key == target:
            first_match = middle   # remember it, but look for an earlier one
            high = middle - 1
        elif middle_key < target:
            low = middle + 1       # target can only be in the right half
        else:
            high = middle - 1      # target can only be in the left half
    return first_match


def merge_sort(items, key=_identity):
    """Return a NEW list with the items sorted ascending by key.

    Divide and conquer: split the list in half, sort each half
    recursively, then merge the two sorted halves.
    Time: O(n log n) best, average and worst. Extra memory: O(n).
    Stable: items with equal keys keep their original order.
    """
    if len(items) <= 1:
        return list(items)
    middle = len(items) // 2
    left_sorted = merge_sort(items[:middle], key)
    right_sorted = merge_sort(items[middle:], key)
    return _merge(left_sorted, right_sorted, key)


def _merge(left, right, key):
    """Merge two already-sorted lists into one sorted list in O(n)."""
    merged = []
    left_index = 0
    right_index = 0
    while left_index < len(left) and right_index < len(right):
        # Take from the right only if it is strictly smaller: this keeps
        # equal items in their original order (stability).
        if key(right[right_index]) < key(left[left_index]):
            merged.append(right[right_index])
            right_index += 1
        else:
            merged.append(left[left_index])
            left_index += 1
    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged


def bubble_sort(items, key=_identity):
    """Return a NEW sorted list using Bubble Sort.

    NOT used by the application. It exists only so the benchmark and tests
    can compare it with merge_sort (the report discusses both).
    Time: O(n) best (already sorted), O(n^2) average and worst.
    """
    result = list(items)
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if key(result[i + 1]) < key(result[i]):
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:      # a full pass with no swaps means it is sorted
            break
    return result
