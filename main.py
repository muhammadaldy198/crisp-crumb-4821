"""Write the one-line grilled cheese recipe to /output/entry.txt.

Pure standard library, deterministic, no network.
"""

import os

LINE = (
    "Mayo the outsides of two ½-inch sourdough slices, toast the inner "
    "faces dry 1min, flip, pile 60g grated Gruyère and 40g sharp cheddar "
    "on the hot crumb, close, cook low 3min a side till deep gold."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert LINE.endswith(".")
    assert LINE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
