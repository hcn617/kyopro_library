"""部分集合に関する高速メビウス変換

入力でリストbが与えられたとき、以下を満たすリストaを計算します。
b[t] = sum(a[s] for s in subsets_of_t)

例えば、b[6] = a[0] + a[2] + a[4] + a[6]


参考url: https://info.atcoder.jp/entry/algorithm_lectures/subset_zeta_mobius
"""


def subset_mobius(b: list[int], n: int | None = None) -> list[int]:
    """部分集合に関する高速メビウス変換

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
                res[t] -= res[t ^ bit]

    return res


def subset_mobius_mod(b: list[int], n: int, mod: int) -> list[int]:
    """部分集合に関する高速メビウス変換(modあり)

    Args:
        b (list[int]): リスト
        n (int): リストの長さが2^nのときのn.
        mod (int): 取り扱う剰余

    Returns:
        list[int]: メビウス変換されたリスト

    Note:
        計算量: O(n * 2^n)
        非破壊的です。
    """
    res = b[:]
    size = 1 << n

    for i in range(n):
        bit = 1 << i
        for t in range(size):
            if (t >> i) & 1:
                res[t] -= res[t ^ bit]
                if res[t] < 0:
                    res[t] += mod

    return res
