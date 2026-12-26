# RF Receiver Validation

A small Python test bench for simulated radio receivers. It measures each receiver, compares the results with specification limits, calibrates the DC offset and suggests why a chip failed.

This is a learning project. All chips are simulated and the limits are my own example values.

## Results

| | Passed |
|---|---|
| Before calibration | 12 of 20 |
| After calibration | 13 of 20 |

![DC offset before and after calibration](calibration.png)

Two chips had a DC leak. Calibration can correct up to 32 mV, so it fixed chip 14 (40 mV) but not chip 16 (45 mV).

## What it measures

| Test | Limit | How |
|---|---|---|
| Gain | 39 to 41 dB | Send a sine wave and compare output with input |
| Noise figure | up to 6 dB | Send silence and measure the noise at the output |
| DC offset | -10 to 10 mV | Send silence and take the average output |

## AI fault diagnosis

The Gemini API gets the measurements of the 8 failed chips and names the likely fault. I compared its answers with the known faults and with a simple rule:

| Method | Correct |
|---|---|
| AI | 8 of 8 |
| Simple rule | 8 of 8 |

For these simple faults a rule is enough. AI would be more useful where one symptom can have several causes.

## How to run

    pip install -r requirements.txt
    python main.py
    python plot_results.py
    python -m pytest

`diagnose.py` also needs a Gemini API key in a `.env` file:

    GEMINI_API_KEY=your_key

## Limitations

- The receiver model is much simpler than a real chip
- Each faulty chip has only one fault
- The next step is to test a real receiver (RTL-SDR)

Built step by step with the support of AI (Claude).
