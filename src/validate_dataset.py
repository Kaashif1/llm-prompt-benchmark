import csv
from collections import Counter
from pathlib import Path

dataset_path = Path(__file__).resolve().parent.parent / "datasets" / "benchmark.csv"

with open(dataset_path, "r", encoding="utf-8", newline="") as file:
    dataset = list(csv.DictReader(file))

print("Total test cases:", len(dataset))

print("\nCategories:")
for category, count in Counter(row["category"] for row in dataset).items():
    print(category, count)

print("\nDifficulty distribution:")
for difficulty, count in Counter(row["difficulty"] for row in dataset).items():
    print(difficulty, count)

print("\nDataset splits:")
for split, count in Counter(row["split"] for row in dataset).items():
    print(split, count)

assert len(dataset) == 100
assert len({row["id"] for row in dataset}) == 100
assert all(all(row.values()) for row in dataset)

print("\nDataset validation successful!")