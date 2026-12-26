import pytest

from calibration import calibrate_dc
from measurements import check, measure_dc_offset, measure_gain, run_tests
from receiver import Receiver


def test_good_chip_passes_everything():
    results = run_tests(Receiver())
    for name, value in results.items():
        assert check(name, value) == "PASS"


def test_gain_is_measured_correctly():
    chip = Receiver(gain_db=35)
    assert measure_gain(chip) == pytest.approx(35, abs=0.1)


def test_dc_leak_is_found():
    chip = Receiver(dc_offset=0.048)
    assert check("DC offset, mV", measure_dc_offset(chip)) == "FAIL"


def test_calibration_removes_small_offset():
    chip = Receiver(dc_offset=0.020)
    calibrate_dc(chip)
    assert abs(measure_dc_offset(chip)) < 1


def test_calibration_cannot_fix_large_offset():
    chip = Receiver(dc_offset=0.045)
    calibrate_dc(chip)
    assert check("DC offset, mV", measure_dc_offset(chip)) == "FAIL"
    