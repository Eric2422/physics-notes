import matplotlib.pyplot as plt
import numpy as np

CAPACITANCE = 1
RESISTANCE = 1
INITIAL_CHARGE = 1
TIME_CONST = 1 / (RESISTANCE * CAPACITANCE)
VOLTAGE = 1

if __name__ == "__main__":
    fig, ax = plt.subplot()

    time_range = np.linspace(0, 60, num=100)
    ax.plot(
        time_range,
        VOLTAGE * CAPACITANCE * (1 - np.exp(-time_range / TIME_CONST))
    )
