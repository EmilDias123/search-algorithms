import matplotlib.pyplot as plt


def graph(listGraph, color):
    Y = listGraph
    n = len(listGraph)
    X = list(range(4,10))
    plt.plot(X, Y, color=color, marker=".", alpha=1.0)

def graphShow():

    # ось X
    plt.xlim(3, 10)
    plt.xticks(range(3, 11))

    # ось Y (логарифмическая)
    plt.yscale("log")

    yticks = [
        0.0001,
        0.01,
        1,
        100,
        10000,
        1000000,
        100000000,
        10000000000,
        1000000000000
    ]

    plt.yticks(yticks)

    plt.grid(True, which="both")
    plt.show()