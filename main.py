"""Emit the dating profile this fridge would write for its owner."""

import os

# One earnest profile line: the contents do the confessing, and the
# closing wish lands the joke.
PROFILE_LINE = (
    "Emotionally available and financially stable; currently storing nine "
    "mustards, a fossilized lemon half, and leftovers from a relationship "
    "that ended in March; seeks someone who finishes things."
)

CHAR_LIMIT = 200


def main() -> None:
    if not 1 <= len(PROFILE_LINE) <= CHAR_LIMIT:
        raise ValueError(
            f"profile line runs {len(PROFILE_LINE)} chars; cap is {CHAR_LIMIT}"
        )
    target_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as sink:
        sink.write(PROFILE_LINE)
    print(len(PROFILE_LINE))


if __name__ == "__main__":
    main()
