import numpy as np

THERMAL_NOISE = 0.32e-6   # natural noise at the input in volts (0.32 microvolts)


class Receiver:
    def __init__(self, gain_db=40, noise_figure_db=5, dc_offset=0.002, seed=1):
        self.gain_db = gain_db
        self.noise_figure_db = noise_figure_db
        self.dc_offset = dc_offset
        self.dc_correction = 0
        self.rng = np.random.default_rng(seed)

    def process(self, signal):
        gain = 10 ** (self.gain_db / 20)
        noise_level = THERMAL_NOISE * 10 ** (self.noise_figure_db / 20)
        noise = self.rng.normal(0, noise_level, len(signal))
        return (signal + noise) * gain + self.dc_offset - self.dc_correction