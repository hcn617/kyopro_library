"""部分集合に関する高速ゼータ変換

入力でリストaが与えられたとき、以下のようなリストbを計算します。
b[t] = sum(a[s] for s in subsets_of_t)

例えば、b[6] = a[0] + a[2] + a[4] + a[6]


参考url: https://info.atcoder.jp/entry/algorithm_lectures/subset_zeta_mobius
"""


def subset_zeta(a: list[int], n: int | None = None) -> list[int]:
    """部分集合に関する高速ゼータ変換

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
                res[t | b] += res[t]

    return res


def subset_zeta_mod(a: list[int], n: int, mod: int) -> list[int]:
    """部分集合に関する高速ゼータ変換(modあり)

    Args:
        n (int): リストの長さが2^nのときのn.
        a (list[int]): リスト
        mod (int): 取り扱う剰余

    Returns:
        list[int]: ゼータ変換されたリスト

    Note:
        計算量: O(n * 2^n)
        非破壊的です。
    """
    res = a[:]
    size = 1 << n

    for i in range(n):
        b = 1 << i
        step = b << 1
        for l in range(0, size, step):
            r = l | b
            for t in range(l, r):
                tb = t | b
                res[tb] += res[t]
                if res[tb] >= mod:
                    res[tb] -= mod

    return res
