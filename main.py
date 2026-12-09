import os

# Spot $59.81, 24h range $58.54-$61.11 (Coinbase/Kraken, 2026-12-09 01:47 UTC).
# Call: a sweep below the prior low, not a retest that holds.
ENTRY = (
    "$57.86: rejection above $61 flips $60 to resistance; "
    "sellers sweep the prior 24h low on the retest."
)


def main():
    assert 1 <= len(ENTRY) <= 180 and "\n" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
