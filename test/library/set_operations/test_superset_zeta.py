"""superset_zeta関数のテストモジュール"""

import pytest

from library.set_operations.superset_zeta import superset_zeta


@pytest.mark.parametrize(
    "a, n, expected",
    [
        ([3, 1, 4, 1, 5, 9, 2, 6], 3, [31, 17, 13, 7, 22, 15, 8, 6]),
        ([2, 7, 1, 8], 2, [18, 15, 9, 8]),
    ],
)
def test_superset_zeta(a: list[int], n: int, expected: list[int]) -> None:
    """superset_zeta関数のテスト"""
    assert superset_zeta(a, n) == expected
    assert superset_zeta(a, None) == expected
    assert superset_zeta(a) == expected
