import csv
import json

with open("translations.json", encoding="utf-8") as f:
    translations = json.load(f)

missing = []

with open("words.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)

    for row in reader:

        sentence = row["sentence"]

        if sentence not in translations:
            missing.append(sentence)

print(f"missing: {len(missing)}")

for i, sentence in enumerate(missing, start=1):
    print(f"{i:03d}: {sentence}")
