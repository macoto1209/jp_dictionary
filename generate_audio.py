import csv
import subprocess
from pathlib import Path

VOICE = "Otoya (Enhanced)"

Path("audio/word").mkdir(parents=True, exist_ok=True)
Path("audio/sentence").mkdir(parents=True, exist_ok=True)

with open("words.csv", encoding="utf-8") as f:

    rows = csv.DictReader(f)

    for row in rows:

        idx = row["id"]

        word = row["word"]

        sentence = row["sentence"]

        print(f"Generating {idx} {word}")

        subprocess.run([
            "say",
            "-v",
            VOICE,
            "-o",
            f"audio/word/{idx}_{word}.aiff",
            word
        ])

        subprocess.run([
            "say",
            "-v",
            VOICE,
            "-o",
            f"audio/sentence/{idx}_{word}.aiff",
            sentence
        ])

print("Done")
