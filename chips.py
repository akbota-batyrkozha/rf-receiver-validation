import numpy as np

from receiver import Receiver

FAULTS = ["none"] * 12 + ["weak amplifier"] * 3 + ["noisy input"] * 3 + ["dc leak"] * 2


def make_chips():
    rng = np.random.default_rng(7)
    faults = rng.permutation(FAULTS)
    chips = []

    for number, fault in enumerate(faults, start=1):
        gain_db = rng.uniform(39.5, 40.5)
        noise_figure_db = rng.uniform(4, 5.5)
        dc_offset = rng.uniform(-0.005, 0.005)

        if fault == "weak amplifier":
            gain_db -= rng.uniform(3, 8)
        elif fault == "noisy input":
            noise_figure_db += rng.uniform(3, 5)
        elif fault == "dc leak":
            dc_offset += rng.uniform(0.02, 0.05)

        chip = Receiver(gain_db, noise_figure_db, dc_offset, seed=number)
        chips.append((number, fault, chip))

    return chips
