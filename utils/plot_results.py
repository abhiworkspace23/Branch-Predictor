import matplotlib.pyplot as plt

def plot_accuracy(results):
    """
    results: dict → {"Model Name": accuracy}
    """

    names = list(results.keys())
    values = list(results.values())

    plt.figure(figsize=(8,5))
    plt.bar(names, values)

    plt.ylabel("Accuracy")
    plt.title("Branch Predictor Comparison")

    for i, v in enumerate(values):
        plt.text(i, v + 0.005, f"{v:.3f}", ha='center')

    plt.ylim(0, 1)
    plt.tight_layout()
    plt.savefig("branch_predictor_results.png")
    plt.show()