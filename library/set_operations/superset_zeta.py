"""上位集合に関する高速ゼータ変換

入力でリストaが与えられたとき、以下のようなリストbを計算します。
b[t] = sum(a[s] for s in superset_of_t)

例えば、b[2] = a[2] + a[3] + a[6] + a[7]


参考url: https://info.atcoder.jp/entry/algorithm_lectures/subset_zeta_mobius
"""


def superset_zeta(a: list[int], n: int | None = None) -> list[int]:
    """上位集合に関する高速ゼータ変換

    Args:
        a (list[int]): リスト
        n (int | None, optional): リストの長さが2^nのときのn. Defaults to None.

    Returns:
        list[int]: ゼータ変換されたリスト

    Note:
        計算量: O(n * 2^n)
        非破壊的です。
    """
    res = a[:]
    self_n = n if n is not None else len(a).bit_length() - 1
    size = 1 << self_n

    for i in range(self_n):
        b = 1 << i
        step = b << 1
        for l in range(0, size, step):
            r = l | b
            for t in range(l, r):
                res[t] += res[t | b]

    return res
