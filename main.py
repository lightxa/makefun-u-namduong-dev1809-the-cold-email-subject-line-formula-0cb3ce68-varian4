"""Write the cold email subject line formula entry.

The entry pairs a reusable subject line template with one concrete
example, checks that the combined text stays under forty words, and
writes the result to the entry output file.
"""

import os

LINES = [
    "Formula: {recent trigger}: {measurable outcome} in {timeframe} for {role}, without {usual cost}",
    "Example: Saw your new Berlin office: payroll setup in 3 days for finance leads, without new software",
]


def main() -> None:
    text = "\n".join(LINES) + "\n"
    word_count = len(text.split())
    assert word_count < 40, f"Entry must be under 40 words, got {word_count}"

    if os.path.isdir("/output"):
        output_path = "/output/entry.txt"
    else:
        os.makedirs("output", exist_ok=True)
        output_path = os.path.join("output", "entry.txt")

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(text)

    print(text, end="")
    print(f"Word count: {word_count}")


if __name__ == "__main__":
    main()
