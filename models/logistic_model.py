from sklearn.linear_model import LogisticRegression

def train_lr(X_train, y_train):
    model = LogisticRegression(max_iter=500)
    model.fit(X_train, y_train)
    return model