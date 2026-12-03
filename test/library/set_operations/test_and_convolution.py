"""and_convolution関数のテストモジュール"""

import pytest

from library.set_operations.and_convolution import and_convolution


@pytest.mark.parametrize(
    "a, b, n, expected",
    [
        (
            [3, 1, 4, 1, 5, 9, 2, 6],
            [2, 7, 1, 8, 2, 8, 1, 7],
            3,
            [341, 222, 94, 63, 149, 183, 22, 42],
        ),
    ],
)
def test_and_convolution(a: list[int], b: list[int], n: int, expected: list[int]) -> None:
    """and_convolution関数のテスト"""
    assert and_convolution(a, b, n) == expected
