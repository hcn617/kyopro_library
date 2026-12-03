"""superset_mobius関数のテストモジュール"""

import pytest

from library.set_operations.superset_mobius import superset_mobius


@pytest.mark.parametrize(
    "a, n, expected",
    [
        ([31, 17, 13, 7, 22, 15, 8, 6], 3, [3, 1, 4, 1, 5, 9, 2, 6]),
        ([18, 15, 9, 8], 2, [2, 7, 1, 8]),
    ],
)
def test_superset_mobius(a: list[int], n: int, expected: list[int]) -> None:
    """superset_mobius関数のテスト"""
    assert superset_mobius(a, n) == expected
    assert superset_mobius(a, None) == expected
    assert superset_mobius(a) == expected
