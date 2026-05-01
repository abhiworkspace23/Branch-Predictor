from data.dataset import generate_trace
from features.preprocessing import make_windows
from models.two_bit import TwoBitCounter
from models.gshare import GShare
from models.logistic_model import train_lr
from evaluation.evaluate import evaluate
from utils.plot_results import plot_accuracy

def main():
    trace = generate_trace()

    X, y = make_windows(trace)

    split = int(0.8 * len(X))
    X_train, X_test = X[:split], X[split:]
    y_train, y_test = y[:split], y[split:]

    results = {}

    # 🔹 Logistic Regression
    lr_model = train_lr(X_train, y_train)
    lr_preds = lr_model.predict(X_test)
    results["Logistic"] = evaluate(y_test, lr_preds, "Logistic Regression")

    # 🔹 2-bit Counter
    counter = TwoBitCounter()
    preds_2bit = []

    for val in trace:
        preds_2bit.append(counter.predict())
        counter.update(val)

    acc_2bit = sum([1 for i in range(1, len(trace)) if preds_2bit[i-1] == trace[i]]) / (len(trace)-1)
    print(f"2-bit Counter Accuracy: {acc_2bit:.4f}")
    results["2-bit"] = acc_2bit

    # 🔹 GShare
    gshare = GShare()
    preds_gs = []

    for i, val in enumerate(trace):
        pc = i // 500
        preds_gs.append(gshare.predict(pc))
        gshare.update(pc, val)

    acc_gs = sum([1 for i in range(1, len(trace)) if preds_gs[i-1] == trace[i]]) / (len(trace)-1)
    print(f"GShare Accuracy: {acc_gs:.4f}")
    results["GShare"] = acc_gs

    # 🔹 Plot results using utils
    plot_accuracy(results)


if __name__ == "__main__":
    main()