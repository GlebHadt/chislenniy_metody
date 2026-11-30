import numpy as np

M1 = list((
    list((1, 2)),
    list((2, 4))
))
v1 = list((
    list((3,)),
    list((6,))
))

M2 = list((
    list((1, 2)),
    list((2, 4))
))
v2 = list((
    list((3,)),
    list((7,))
))

M3 = list((
    list((1, 1)),
    list((1, 1.000001))
))
v3 = list((
    list((2,)),
    list((2.000001,))
))

items = (
    ("A1", "b1", M1, v1),
    ("A2", "b2", M2, v2),
    ("A3", "b3", M3, v3)
)

print()
for title_a, title_b, mat, vec in items:
    print(f"det {title_a} = {np.linalg.det(mat)}")
    print(f"rank {title_a} = {np.linalg.matrix_rank(mat)}")
    print(f"rank {title_a}|{title_b} = {np.linalg.matrix_rank(np.column_stack([mat, vec]))}")
    print(f"cond {title_a} = {np.linalg.cond(mat)}")
