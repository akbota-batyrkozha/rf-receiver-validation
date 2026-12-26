import pandas as pd
from dotenv import load_dotenv
from google import genai

from measurements import check

MODEL = "gemini-3.8-flash"
FAULTS = ["weak amplifier", "noisy input", "dc leak"]

PROMPT = """You help a test engineer find out why receiver chips failed.

Normal values:
- Gain: 39 to 41 dB
- Noise figure: up to 6 dB
- DC offset: -10 to 10 mV

Possible faults:
- weak amplifier: the chip does not amplify the signal enough
- noisy input: the chip adds too much noise of its own
- dc leak: a constant voltage leaks into the output

Answer with one line per chip in this format: chip;fault;short reason
Use only the three fault names above. Do not add any other text.

Chips:
"""


def build_prompt(chips):
    lines = []
    for _, row in chips.iterrows():
        lines.append(
            f"{row['Chip']}: gain {row['Gain, dB']} dB, "
            f"noise figure {row['Noise figure, dB']} dB, "
            f"DC offset {row['DC offset, mV']} mV"
        )
    return PROMPT + "\n".join(lines)


def parse_answer(text):
    faults = {}
    reasons = {}
    for line in text.strip().splitlines():
        parts = line.split(";", 2)
        if len(parts) == 3 and parts[0].strip().isdigit():
            fault = parts[1].strip()
            if fault in FAULTS:
                faults[int(parts[0])] = fault
                reasons[int(parts[0])] = parts[2].strip()
    return faults, reasons


def simple_rule(row):
    if check("Gain, dB", row["Gain, dB"]) == "FAIL":
        return "weak amplifier"
    if check("Noise figure, dB", row["Noise figure, dB"]) == "FAIL":
        return "noisy input"
    return "dc leak"


load_dotenv()
client = genai.Client()

table = pd.read_csv("results.csv")
failed = table[table["Result"] == "FAIL"].copy()

answer = client.interactions.create(model=MODEL, input=build_prompt(failed))
faults, reasons = parse_answer(answer.output_text)

failed["AI"] = failed["Chip"].map(faults).fillna("unknown")
failed["Rule"] = failed.apply(simple_rule, axis=1)
failed["Reason"] = failed["Chip"].map(reasons).fillna("")

print(failed[["Chip", "Real fault", "AI", "Rule"]].to_string(index=False))
print()
for _, row in failed.iterrows():
    print(f"Chip {row['Chip']}: {row['Reason']}")

ai_correct = (failed["AI"] == failed["Real fault"]).sum()
rule_correct = (failed["Rule"] == failed["Real fault"]).sum()
print()
print("AI correct:  ", ai_correct, "of", len(failed))
print("Rule correct:", rule_correct, "of", len(failed))

failed[["Chip", "Real fault", "AI", "Rule", "Reason"]].to_csv("diagnosis.csv", index=False)
print("Saved: diagnosis.csv")