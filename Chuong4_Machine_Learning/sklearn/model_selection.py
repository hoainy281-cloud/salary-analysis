import numpy as np
import pandas as pd

def train_test_split(*arrays, test_size=0.25, random_state=None, shuffle=True):
    if len(arrays) == 0:
        raise ValueError("At least one array required")
    n = len(arrays[0])
    if isinstance(test_size, float):
        n_test = int(np.round(n * test_size))
    else:
        n_test = int(test_size)

    if shuffle:
        rng = np.random.RandomState(random_state)
        indices = rng.permutation(n)
    else:
        indices = np.arange(n)

    test_idx = indices[:n_test]
    train_idx = indices[n_test:]

    res = []
    for arr in arrays:
        if isinstance(arr, (pd.DataFrame, pd.Series)):
            res.append(arr.iloc[train_idx].reset_index(drop=True))
            res.append(arr.iloc[test_idx].reset_index(drop=True))
        else:
            arr_np = np.asarray(arr)
            res.append(arr_np[train_idx])
            res.append(arr_np[test_idx])
    return res
