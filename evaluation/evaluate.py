from sklearn.metrics import accuracy_score

def evaluate(y_true, y_pred, name="Model"):
    acc = accuracy_score(y_true, y_pred)
    print(f"{name} Accuracy: {acc:.4f}")
    return acc