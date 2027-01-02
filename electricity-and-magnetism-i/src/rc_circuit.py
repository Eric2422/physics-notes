import matplotlib.pyplot as plt
import numpy as np

from scipy import constants

CAPACITANCE = 5e-6
RESISTANCE = 50
EMF = 9
INITIAL_CHARGE = EMF * CAPACITANCE
TIME_CONST = 1 / (RESISTANCE * CAPACITANCE)

if __name__ == "__main__":
    fig, ax = plt.subplots()

    time_range = np.linspace(0, 3 * constants.hour, num=100)

    ax.set_title("Charge vs Time")
    ax.set_ylabel("Charge (C)")
    ax.set_xlabel("Time (s)")
    ax.plot(
        time_range,
        EMF * CAPACITANCE * (1 - np.exp(-time_range / TIME_CONST))
    )
    plt.show()
