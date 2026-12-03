"""subset_zeta関数のテストモジュール"""

import pytest

from library.set_operations.subset_zeta import subset_zeta


@pytest.mark.parametrize(
    "a, n, expected",
    [
        ([3, 1, 4, 1, 5, 9, 2, 6], 3, [3, 4, 7, 9, 8, 18, 14, 31]),
        ([2, 7, 1, 8], 2, [2, 9, 3, 18]),
    ],
)
def test_subset_zeta(a: list[int], n: int, expected: list[int]) -> None:
    """subset_zeta関数のテスト"""
    assert subset_zeta(a, n) == expected
    assert subset_zeta(a, None) == expected
    assert subset_zeta(a) == expected
