"""subsets_generator関数のテストモジュール"""

import pytest

from library.set_operations.get_subsets import subsets_generator


@pytest.mark.parametrize(
    "value, expected",
    [
        (0, [0]),
        (1, [1, 0]),
        (2, [2, 0]),
        (3, [3, 2, 1, 0]),
        (4, [4, 0]),
        (5, [5, 4, 1, 0]),
        (6, [6, 4, 2, 0]),
        (7, [7, 6, 5, 4, 3, 2, 1, 0]),
    ],
)
def test_subsets_generator(value: int, expected: list[int]) -> None:
    """subsets_generator関数のテスト"""
    assert list(subsets_generator(value)) == expected
