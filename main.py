"""One-line cheeseburger recipe entry builder.

Assembles the final one-liner from ordered cooking-step fragments,
verifies it fits the 160-character budget, and writes it out.
"""

import os

# The recipe, broken into the moves a short-order cook actually makes:
# smash, flip, melt, stack. Each fragment keeps its own punctuation
# so joining them with single spaces reproduces the entry verbatim.
FRAGMENTS = [
    "Smash a salted 80/20 patty thin on a hot griddle,",
    "flip once,",
    "melt American cheese,",
    "stack on a toasted bun with pickles, onion, ketchup and mustard.",
]

CHAR_LIMIT = 160


def build_entry() -> str:
    """Join the cooking steps into the single-line recipe."""
    return " ".join(FRAGMENTS)


def output_path() -> str:
    """Prefer the grader mount, fall back to the working directory."""
    env_dir = os.environ.get("OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> None:
    entry = build_entry()
    assert len(entry) <= CHAR_LIMIT, (
        f"entry is {len(entry)} chars, limit is {CHAR_LIMIT}"
    )
    assert "\n" not in entry, "entry must stay on one line"
    path = output_path()
    try:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(entry + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(entry + "\n")
    print(entry)
    print(f"chars: {len(entry)}/{CHAR_LIMIT}")


if __name__ == "__main__":
    main()
