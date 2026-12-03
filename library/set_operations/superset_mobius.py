"""上位集合に関する高速メビウス変換

入力でリストbが与えられたとき、以下を満たすリストaを計算します。
b[t] = sum(a[s] for s in superset_of_t)

例えば、b[2] = a[2] + a[3] + a[6] + a[7]


参考url: https://info.atcoder.jp/entry/algorithm_lectures/subset_zeta_mobius
"""


def superset_mobius(b: list[int], n: int | None = None) -> list[int]:
    """上位集合に関する高速メビウス変換

    Args:
        b (list[int]): リスト
        n (int | None, optional): リストの長さが2^nのときのn. Defaults to None.

    Returns:
        list[int]: メビウス変換されたリスト

    Note:
        計算量: O(n * 2^n)
        非破壊的です。
    """
    res = b[:]
    self_n = n if n is not None else len(b).bit_length() - 1
    size = 1 << self_n

    for i in range(self_n):
        bit = 1 << i
        for t in range(size):
            if (t >> i) & 1:
                res[t ^ bit] -= res[t]

    return res
