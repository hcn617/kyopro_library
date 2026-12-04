"""subset_mobius関数のテストモジュール"""

import pytest

from library.set_operations.subset_mobius import subset_mobius, subset_mobius_mod
from library.set_operations.subset_zeta import subset_zeta_mod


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


@pytest.mark.parametrize(
    "b, n, mod, expected",
    [
        (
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
            3,
            998244353,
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
        ),
    ],
)
def test_subset_mobius_mod(
    b: list[int], n: int, mod: int, expected: list[int]
) -> None:
    """subset_mobius_mod関数のテスト"""
    assert subset_mobius_mod(b, n, mod) == expected


def test_subset_zeta_mobius_mod_round_trip() -> None:
    """剰余ありゼータ変換とメビウス変換が互いに逆変換になるテスト"""
    a = [907196089, 231654014, 276656126, 309122742, 154907278, 721650866, 321911660, 976768611]
    n = 3
    mod = 998244353

    zeta = subset_zeta_mod(a, n, mod)
    assert subset_mobius_mod(zeta, n, mod) == a


