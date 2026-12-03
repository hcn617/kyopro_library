"""ビットOR畳み込み

以下の式を満たすリストCを計算します。
C[w] = sum_{u | v == w} A[u] * B[v]

参考url: https://info.atcoder.jp/entry/algorithm_lectures/subset_zeta_mobius
"""

from library.set_operations.subset_mobius import subset_mobius
from library.set_operations.subset_zeta import subset_zeta


def or_convolution(a: list[int], b: list[int], n: int | None = None) -> list[int]:
    """ビットOR畳み込み

    Args:
        a (list[int]): リストA
        b (list[int]): リストB
        n (int | None, optional): リストの長さが2^nのときのn. Defaults to None.

    Returns:
        list[int]: 畳み込みされたリストC

    Note:
        計算量: O(n * 2^n)
    """
    self_n = n if n is not None else len(a).bit_length() - 1
    assert len(a) == len(b) == (1 << self_n)
    za = subset_zeta(a, self_n)
    zb = subset_zeta(b, self_n)
    size = 1 << self_n
    d = [za[u] * zb[u] for u in range(size)]
    return subset_mobius(d, self_n)
