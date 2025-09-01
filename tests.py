# tests.py
"""
Pytest test suite for process_items
- 6 tests total: 3 normal, 2 edge, 1 property-like
- Uses pytest (Python 3.8+)
- Includes a fixture that mocks filesystem and network calls (unittest.mock)
- Each test includes metadata: filename suggestion, rationale, expected outcome, run command
- All tests collected in this single file (tests.py)
"""

import pytest
from unittest import mock
import socket

# Attempt to import the function under test. Adjust as needed to match your project.
try:
    from process_items import process_items  # preferred: place function in process_items.py
except Exception:
    try:
        from module_under_test import process_items  # fallback name example
    except Exception:
        pytest.skip("Could not import process_items; adjust import path in tests.py", allow_module_level=True)


@pytest.fixture()
def no_io_calls():
    """Fixture to mock filesystem/network calls to demonstrate that none are used.
    - Mocks builtins.open and socket.socket and asserts they are never called.
    """
    with mock.patch("builtins.open") as m_open, mock.patch("socket.socket") as m_socket:
        yield m_open, m_socket
        m_open.assert_not_called()
        m_socket.assert_not_called()


# ---------------------------------------------------------------------------
# Test 1: Normal case — basic counting
# Filename suggestion: test_process_items_basic_counts.py
# Rationale: Verify that repeated strings are counted correctly in a simple list.
# Expected outcome: {'a': 2, 'b': 1}
# Run command: pytest -q tests.py -k test_process_items_basic_counts
# ---------------------------------------------------------------------------
def test_process_items_basic_counts(no_io_calls):
    items = ["a", "b", "a"]
    expected = {"a": 2, "b": 1}
    assert process_items(items) == expected


# ---------------------------------------------------------------------------
# Test 2: Normal case — case sensitivity
# Filename suggestion: test_process_items_case_sensitivity.py
# Rationale: Ensure 'A' and 'a' are treated as distinct keys (case-sensitive behavior).
# Expected outcome: {'A': 2, 'a': 3}
# Run command: pytest -q tests.py -k test_process_items_case_sensitivity
# ---------------------------------------------------------------------------
def test_process_items_case_sensitivity(no_io_calls):
    items = ["A", "a", "A", "a", "a"]
    expected = {"A": 2, "a": 3}
    assert process_items(items) == expected


# ---------------------------------------------------------------------------
# Test 3: Normal case — multiple duplicates
# Filename suggestion: test_process_items_multiple_duplicates.py
# Rationale: Verify correct counts for multiple repeated values across the list.
# Expected outcome: {'x': 5, 'y': 2}
# Run command: pytest -q tests.py -k test_process_items_multiple_duplicates
# ---------------------------------------------------------------------------
def test_process_items_multiple_duplicates(no_io_calls):
    items = ["x"] * 5 + ["y"] * 2
    expected = {"x": 5, "y": 2}
    assert process_items(items) == expected


# ---------------------------------------------------------------------------
# Test 4: Edge case — empty input list
# Filename suggestion: test_process_items_empty_input.py
# Rationale: An empty list should produce an empty dict.
# Expected outcome: {}
# Run command: pytest -q tests.py -k test_process_items_empty_input
# ---------------------------------------------------------------------------
def test_process_items_empty_input(no_io_calls):
    items = []
    expected = {}
    assert process_items(items) == expected


# ---------------------------------------------------------------------------
# Test 5: Edge case — non-string element in iterable
# Filename suggestion: test_process_items_non_string_element.py
# Rationale: A non-str element should raise TypeError with an informative message.
# Expected outcome: raises TypeError with message containing "items[1] is not a str (got int)"
# Run command: pytest -q tests.py -k test_process_items_non_string_element
# ---------------------------------------------------------------------------
def test_process_items_non_string_element(no_io_calls):
    items = ["a", 1, "b"]
    with pytest.raises(TypeError) as excinfo:
        process_items(items)
    msg = str(excinfo.value)
    assert "items[1] is not a str (got int)" in msg


# ---------------------------------------------------------------------------
# Test 6: Property-like test — order invariance and count-sum invariant
# Filename suggestion: test_process_items_order_invariance_property.py
# Rationale: The counts should be independent of item order; sum of counts equals input length.
# Expected outcome: Dict of counts identical across permutations; sum(values) == len(input) for each case.
# Run command: pytest -q tests.py -k test_process_items_order_invariance_property
# ---------------------------------------------------------------------------
def test_process_items_order_invariance_property(no_io_calls):
    base = ["apple", "banana", "apple", "cherry", "banana", "apple"]
    permutations = [
        base,
        list(reversed(base)),
        ["banana", "apple", "cherry", "apple", "apple", "banana"],  # a different order
    ]
    expected = {"apple": 3, "banana": 2, "cherry": 1}

    for seq in permutations:
        result = process_items(seq)
        # Order invariance
        assert result == expected
        # Invariant: total counts equal length of input sequence
        assert sum(result.values()) == len(seq)