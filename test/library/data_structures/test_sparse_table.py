import typing

import pytest

from library.data_structures.sparse_table import SparseTable


@pytest.mark.parametrize(
    "lst, func, left, right, expected",
    [
        ([1], min, 0, 1, 1),
        ([5], min, 0, 1, 5),
        ([2, 3], min, 0, 2, 2),
        ([2, 3, 1], min, 0, 3, 1),
    ],
)
def test_sparse_table_query(
    lst: list[int],
    func: typing.Callable[[int, int], int],
    left: int,
    right: int,
    expected: int,
) -> None:
    st = SparseTable(lst, func)
    assert st.query(left, right) == expected
