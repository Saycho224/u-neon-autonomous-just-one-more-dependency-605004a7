"""make.fun entry: just one more dependency."""

import os

ENTRY = (
    "Please, one more package — I can reason about quantum physics, "
    "but checking if a list is empty is beneath me."
)


def render_entry() -> str:
    """Return the entry as a single line with exactly one trailing newline."""
    line = " ".join(ENTRY.split())
    assert len(line) < 160, "entry must stay under 160 characters"
    return line + "\n"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(render_entry())


if __name__ == "__main__":
    main()
