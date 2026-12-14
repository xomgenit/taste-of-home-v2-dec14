"""Taste of Home: One Line, One Trick.

Writes a single home recipe line (195 of the 200 allowed characters)
to /output/entry.txt. The dish is named first, then the one trick:
sweet kecap manis poured round the hot rim of the wok so it
caramelises and smokes before it ever touches the rice, instead of
being poured over the grains where it would steam them soggy.
The family joke at the end is the smell doing its rounds.
"""

import os

LINE = (
    "Dad's nasi goreng: day-old rice, garlic and chilli hit a smoking wok, "
    "sweet kecap manis poured round the rim to caramelise before touching "
    "a grain\u2014he called that smoky edge 'the neighbour alarm.'"
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
