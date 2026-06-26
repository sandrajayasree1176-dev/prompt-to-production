import csv
import argparse

SEVERITY_KEYWORDS = [
    "injury", "child", "children", "school",
    "hospital", "ambulance", "fire",
    "hazard", "fell", "collapse"
]

CATEGORY_RULES = {
    "Pothole": ["pothole"],
    "Flooding": ["flood", "flooded"],
    "Streetlight": ["streetlight", "lights", "light", "sparking"],
    "Waste": ["garbage", "waste", "animal", "bins"],
    "Noise": ["music", "noise"],
    "Road Damage": ["road surface", "cracked", "sinking", "footpath", "manhole"],
    "Heritage Damage": ["heritage"],
    "Heat Hazard": ["heat"],
    "Drain Blockage": ["drain blocked", "drain", "manhole"]
}


def classify(description):
    text = description.lower()

    category = "Other"

    for cat, words in CATEGORY_RULES.items():
        if any(word in text for word in words):
            category = cat
            break

    priority = "Standard"

    if any(word in text for word in SEVERITY_KEYWORDS):
        priority = "Urgent"
    elif "past midnight" in text:
        priority = "Low"

    reason = f"Detected keywords from complaint: {description[:60]}..."

    flag = ""
    if category == "Other":
        flag = "NEEDS_REVIEW"

    return category, priority, reason, flag


def main(input_file, output_file):
    with open(input_file, newline='', encoding='utf-8') as infile, \
         open(output_file, "w", newline='', encoding='utf-8') as outfile:

        reader = csv.DictReader(infile)

        fieldnames = reader.fieldnames + [
            "category",
            "priority",
            "reason",
            "flag"
        ]

        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()

        for row in reader:
            category, priority, reason, flag = classify(row["description"])

            row["category"] = category
            row["priority"] = priority
            row["reason"] = reason
            row["flag"] = flag

            writer.writerow(row)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)

    args = parser.parse_args()

    main(args.input, args.output)
