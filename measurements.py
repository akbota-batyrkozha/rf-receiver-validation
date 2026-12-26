import numpy as np

from receiver import THERMAL_NOISE

SAMPLE_RATE = 1_000_000
TONE_FREQ = 10_000
AMPLITUDE = 0.001
NUM_SAMPLES = 10_000

LIMITS = {
    "Gain, dB": (39, 41),
    "Noise figure, dB": (0, 6),
    "DC offset, mV": (-10, 10),
}


def measure_gain(chip):
    time = np.arange(NUM_SAMPLES) / SAMPLE_RATE
    signal = AMPLITUDE * np.sin(2 * np.pi * TONE_FREQ * time)
    output = chip.process(signal)
    return 20 * np.log10(output.std() / signal.std())


def measure_noise_figure(chip, gain_db):
    silence = np.zeros(NUM_SAMPLES)
    output = chip.process(silence)
    input_noise = output.std() / 10 ** (gain_db / 20)
    return 20 * np.log10(input_noise / THERMAL_NOISE)


def measure_dc_offset(chip):
    silence = np.zeros(NUM_SAMPLES)
    output = chip.process(silence)
    return output.mean() * 1000


def run_tests(chip):
    gain = measure_gain(chip)
    return {
        "Gain, dB": gain,
        "Noise figure, dB": measure_noise_figure(chip, gain),
        "DC offset, mV": measure_dc_offset(chip),
    }


def check(name, value):
    low, high = LIMITS[name]
    if low <= value <= high:
        return "PASS"
    return "FAIL"