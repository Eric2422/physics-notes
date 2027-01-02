import matplotlib.pyplot as plt
import numpy as np

CAPACITANCE = 10e-6
RESISTANCE = 100e-3
INITIAL_CHARGE = 1
TIME_CONST = 1 / (RESISTANCE * CAPACITANCE)
EMF = 1

if __name__ == "__main__":
    fig, ax = plt.subplots()

    time_range = np.linspace(0, 1, num=100)

    ax.set_title("Charge vs Time")
    ax.set_ylabel("Charge (C)")
    ax.set_xlabel("Time (s)")
    ax.plot(
        time_range,
        EMF * CAPACITANCE * (1 - np.exp(-time_range / TIME_CONST))
    )
    plt.show()
