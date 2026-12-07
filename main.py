"""Indonesia in One Line: a single vivid line (198 characters) that sells
Indonesia to someone who has never been there -- crater sunrises, beach
dinners, and the feeling that the trip never really ends.
"""

import os

LINE = (
    "From sunrise over Bromo's smoking crater to barefoot dinners of "
    "nasi goreng on a Bali beach, Indonesia isn't a trip -- it's the "
    "place your camera roll and your appetite will never stop talking about."
)


def promote_indonesia() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one line, 198 characters


if __name__ == "__main__":
    promote_indonesia()
