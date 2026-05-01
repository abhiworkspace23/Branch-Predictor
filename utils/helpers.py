def split_data(X, y, ratio=0.8):
    split = int(len(X) * ratio)
    return X[:split], X[split:], y[:split], y[split:]