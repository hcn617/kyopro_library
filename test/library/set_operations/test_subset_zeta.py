"""高速ゼータ変換のテストモジュール"""

import pytest

from library.set_operations.subset_zeta import subset_zeta, subset_zeta_mod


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


@pytest.mark.parametrize(
    "a, n, mod, expected",
    [
        (
            [
                907196089,
                231654014,
                276656126,
                309122742,
                154907278,
                721650866,
                321911660,
                976768611,
            ],
            3,
            998244353,
            [
                907196089,
                140605750,
                185607862,
                726384618,
                63859014,
                18919541,
                662426800,
                905134327,
            ],
        ),
    ],
)
def test_subset_zeta_mod(a: list[int], n: int, mod: int, expected: list[int]) -> None:
    """subset_zeta_mod関数のテスト"""
    assert subset_zeta_mod(a, n, mod) == expected
