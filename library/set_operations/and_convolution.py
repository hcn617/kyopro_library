"""ビットAND畳み込み

以下の式を満たすリストCを計算します。
C[w] = sum_{u & v == w} A[u] * B[v]

参考url: https://info.atcoder.jp/entry/algorithm_lectures/subset_zeta_mobius
"""

from library.set_operations.superset_mobius import superset_mobius
from library.set_operations.superset_zeta import superset_zeta


def and_convolution(a: list[int], b: list[int], n: int | None = None) -> list[int]:
    """ビットAND畳み込み

    Args:
        a (list[int]): リストA
        b (list[int]): リストB
        n (int | None, optional): リストの長さが2^nのときのn. Defaults to None.

    Returns:
        list[int]: 畳み込みされたリストC

    Note:
        計算量: O(n * 2^n)

    submitted code url: https://judge.yosupo.jp/submission/421468
    """
    self_n = n if n is not None else len(a).bit_length() - 1
    assert len(a) == len(b) == (1 << self_n)
    za = superset_zeta(a, self_n)
    zb = superset_zeta(b, self_n)
    size = 1 << self_n
    d = [za[u] * zb[u] for u in range(size)]
    return superset_mobius(d, self_n)
