"""部分集合を列挙する"""

import typing


def subsets_generator(state: int) -> typing.Generator[int, None, None]:
    """状態を表す整数から部分集合を列挙する

    Args:
        state (int): 状態を表す整数
    Yields:
        int: 部分集合を表す整数

    つかいかた:
        # 部分集合のリスト
        subset_lst = list(subsets_generator(state))

        # 部分集合を順に出力
        for subset in subsets_generator(state):
            print(subset)
    """
    subset = state
    while True:
        yield subset
        if subset == 0:
            break
        subset = (subset - 1) & state
