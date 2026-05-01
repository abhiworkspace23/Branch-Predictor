import numpy as np

def make_windows(trace, history_len=8):
    X, y = [], []

    for i in range(history_len, len(trace)):
        X.append(trace[i-history_len:i])
        y.append(trace[i])

    return np.array(X), np.array(y)