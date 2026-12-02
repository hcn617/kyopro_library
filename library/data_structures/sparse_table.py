"""Sparse Table

区間の最小値や最大値などを求められます。
一度決めたら後で値は変更できません。

つかいかた例
    # 区間最小値を求めるためのテーブル作成 O(NlogN)
    st = SparseTable(lst, min)

    # 半開区間[l, r)でのlstの最小値を求める O(1)
    ans = st.query(l, r)


確認提出コードurl: https://judge.yosupo.jp/submission/420337

参考url: https://info.atcoder.jp/entry/algorithm_lectures/sparse_table
"""

import typing

T = typing.TypeVar("T")


class SparseTable(typing.Generic[T]):
    """スパーステーブル"""

    def __init__(self, lst: list[T], func: typing.Callable[[T, T], T]) -> None:
        self._func = func

        # テーブル作成
        # table[k][i]:= [i, i+2^k)の区間でのfuncの値
        self._table: list[list[T]] = [lst]
        max_table_depth = len(lst).bit_length()
        for depth in range(1, max_table_depth):
            new_depth_table = []
            for i in range(len(lst) - (1 << depth) + 1):
                new_depth_table.append(
                    func(
                        self._table[depth - 1][i],
                        self._table[depth - 1][i + (1 << (depth - 1))],
                    )
                )
            self._table.append(new_depth_table)

    def query(self, left: int, right: int) -> T:
        """[left, right)の区間でのfuncの値を返す

        Args:
            left (int): 区間の左端
            right (int): 区間の右端
        Returns:
            T: 区間でのfuncの値
        """
        depth = (right - left).bit_length() - 1
        return self._func(
            self._table[depth][left], self._table[depth][right - (1 << depth)]
        )
