class GShare:
    def __init__(self, history_bits=8):
        self.history = 0
        self.pht = [2] * (1 << history_bits)
        self.mask = (1 << history_bits) - 1

    def predict(self, pc):
        idx = (pc ^ self.history) & self.mask
        return 1 if self.pht[idx] >= 2 else 0

    def update(self, pc, actual):
        idx = (pc ^ self.history) & self.mask

        if actual == 1:
            self.pht[idx] = min(3, self.pht[idx] + 1)
        else:
            self.pht[idx] = max(0, self.pht[idx] - 1)

        self.history = ((self.history << 1) | actual) & self.mask