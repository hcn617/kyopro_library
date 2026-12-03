"""subset_mobius関数のテストモジュール"""

import pytest

from library.set_operations.subset_mobius import subset_mobius


@pytest.mark.parametrize(
    "b, n, expected",
    [
        ([3, 4, 7, 9, 8, 18, 14, 31], 3, [3, 1, 4, 1, 5, 9, 2, 6]),
        ([2, 9, 3, 18], 2, [2, 7, 1, 8]),
    ],
)
def test_subset_mobius(b: list[int], n: int, expected: list[int]) -> None:
    """subset_mobius関数のテスト"""
    assert subset_mobius(b, n) == expected
    assert subset_mobius(b, None) == expected
    assert subset_mobius(b) == expected
