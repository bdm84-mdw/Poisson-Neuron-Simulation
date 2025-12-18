import numpy as np
import matplotlib.pyplot as plt


def isi_poisson(rate, duration, seed=None):
    """
    Parameters:
      rate (Float): average firing rate > 0 of the neuron in Hz
      duration (Float): total simulation time in seconds
      seed: the seed for setting numpy.random seed

    Returns: (numpy.ndarray) Spike times of the poisson neuron for a duration given its average firing rate
    """
    if seed is not None:
        np.random.seed(seed)

    spikes = []
    t = 0
    while t < duration:
        isi = np.random.exponential(scale=1.0/rate)
        t += isi
        if t < duration:
            spikes.append(t)
    return np.array(spikes)

def user_input(message: str):
    """
    Parameter(s):
      message (String): Message you will ask to the user for the input

    Return: (Float) a positive float from the Terminal input
    """
    while True:
        try:
            answer = float(input(message))
            if answer > 0:
                return answer
            else:
                print("The number has to be greater than 0.")
        except ValueError:
            print("That's not a valid float. Try again please.")

rate = user_input("Enter the average firing rate (Hz) > 0: ")
duration = user_input("Enter simulation duration (sec) > 0: ")
spikes = isi_poisson(rate, duration)

plt.figure(figsize=(10, 5))
plt.eventplot(spikes, colors='black')
plt.title(
    f"Poisson Spike Train Raster Plot (Rate = {rate} Hz, Duration = {duration} sec)")
plt.xlabel("Time (s)")
plt.yticks([])
plt.show()
