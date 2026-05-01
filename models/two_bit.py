class TwoBitCounter:
    def __init__(self):
        self.state = 2

    def predict(self):
        return 1 if self.state >= 2 else 0

    def update(self, actual):
        if actual == 1:
            self.state = min(3, self.state + 1)
        else:
            self.state = max(0, self.state - 1)