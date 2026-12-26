import numpy as np
import matplotlib.pyplot as plt

from receiver import Receiver

SAMPLE_RATE = 1_000_000   # measurements per second
TONE_FREQ = 10_000        # signal frequency in Hz
AMPLITUDE = 0.001         # signal height in volts (1 mV)
NUM_SAMPLES = 1000        # how many measurements we take


def make_tone():
    time = np.arange(NUM_SAMPLES) / SAMPLE_RATE
    signal = AMPLITUDE * np.sin(2 * np.pi * TONE_FREQ * time)
    return time, signal


time, signal = make_tone()

chip = Receiver() 
output = chip.process(signal)

print("Input max, mV: ", round(signal.max() * 1000, 1))
print("Output max, mV:", round(output.max() * 1000, 1))
print("Output average, mV:", round(output.mean() * 1000, 1))

plt.plot(time[:300] * 1_000_000, signal[:300] * 1000, label="Input")
plt.plot(time[:300] * 1_000_000, output[:300] * 1000, label="Output")
plt.axhline(0, color="gray", linewidth=0.8)
plt.title("Receiver input and output")
plt.xlabel("Time, microseconds")
plt.ylabel("Voltage, mV")
plt.legend()
plt.grid(True)
plt.savefig("signal.png")
print("Saved: signal.png")