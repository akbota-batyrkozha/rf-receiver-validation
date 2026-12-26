import numpy as np

STEP = 0.001              # correction changes in steps of 1 mV
MAX_CORRECTION = 0.032    # the chip can correct up to 32 mV


def calibrate_dc(chip):
    silence = np.zeros(10_000)
    measured = chip.process(silence).mean()

    correction = round(measured / STEP) * STEP
    chip.dc_correction = np.clip(correction, -MAX_CORRECTION, MAX_CORRECTION)
    