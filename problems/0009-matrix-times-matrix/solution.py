import numpy as np
def matrixmul(a:list[list[int|float]], b:list[list[int|float]])-> list[list[int|float]]:
    if not a or not b or len(a[0]) != len(b): return -1
    narr_a = np.array(a)
    narr_b = np.array(b)
    c = np.dot(narr_a, narr_b).tolist()
    return c