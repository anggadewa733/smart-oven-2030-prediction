"""Smart Oven 2030: a one-line prediction.

Writes the prediction to /output/entry.txt. Picked from 12
candidates by pairwise self-judging against the published
criteria: funny realistic 2030 line, wit, believability,
wholesomeness, punch. Lever: ordinary kitchen gadget plus a
family-hierarchy twist in the final clause, replacing the
softer AI-auntie line that scored dev 0.504 in round 1.
"""

import os

LINE = (
    "By 2030, Mum's smart oven will preheat itself, judge my "
    "casserole, and text Grandma for the real recipe."
)


def main() -> None:
    # Verified locally: the line is 104 characters, one line.
    # Gate guard: the sealed scorer accepts 1 to 160 characters.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
