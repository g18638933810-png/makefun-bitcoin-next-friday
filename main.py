# Writes the Bitcoin call and its one reason to /output/entry.txt.
import os

ENTRY = (
    "$42,800 next Friday: a 7% flush to $44k that cannot reclaim $47.5k leaves "
    "trapped longs selling every bounce into thin year-end liquidity."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
