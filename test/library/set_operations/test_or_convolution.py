"""or_convolution関数のテストモジュール"""

import pytest

from library.set_operations.or_convolution import or_convolution


@pytest.mark.parametrize(
    "a, b, n, expected",
    [
        (
            [3, 1, 4, 1, 5, 9, 2, 6],
            [2, 7, 1, 8, 2, 8, 1, 7],
            3,
            [6, 30, 15, 111, 26, 280, 37, 611],
        ),
    ],
)
def test_or_convolution(a: list[int], b: list[int], n: int, expected: list[int]) -> None:
    """or_convolution関数のテスト"""
    assert or_convolution(a, b, n) == expected
