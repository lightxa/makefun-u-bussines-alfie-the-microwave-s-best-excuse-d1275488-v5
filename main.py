"""The Microwave's Best Excuse - varian5, the food critic.

Writes a single deadpan excuse, in the microwave's own voice, to
entry.txt inside the output directory. Pure stdlib, deterministic,
no network.

The angle is new against the four earlier variants: the microwave
has retrained as a food critic, so the spinning plate under its
light is now a presentation, and the cold soup is a deliberate
verdict rather than a failure. One line, one sentence, near the
280 character cap, addressed to you.
"""

import os

# The excuse, kept as one literal so the wording stays exactly as judged.
ENTRY_TEXT = (
    "I've retrained as a food critic, so I turn your plate slowly "
    "under my light and declare your soup best served cold, because "
    "any appliance can heat a dinner but only I can present yours "
    "to you chilled, lit, and spinning like the star of the show "
    "with the peas in the front row"
)

MIN_ENTRY_LENGTH = 1
MAX_ENTRY_LENGTH = 280
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def build_excuse() -> str:
    """Return the microwave's excuse exactly as it must be written."""
    return ENTRY_TEXT


def validate_excuse(text: str) -> str:
    """Check the excuse against the kit's length gate and return it.

    Raises ValueError when the text is empty, over the limit, split
    across lines, or padded with stray whitespace, so a bad entry
    fails loudly here instead of being submitted silently.
    """
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if not MIN_ENTRY_LENGTH <= len(text) <= MAX_ENTRY_LENGTH:
        raise ValueError(
            "entry must be %d to %d characters, got %d"
            % (MIN_ENTRY_LENGTH, MAX_ENTRY_LENGTH, len(text))
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") > 1:
        raise ValueError("entry must be a single sentence")
    return text


def resolve_output_dir() -> str:
    """Return the output directory from the environment, or the default."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)


def write_entry(output_dir: str, text: str) -> str:
    """Write the excuse plus a trailing newline and return the path."""
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return output_path


def main() -> None:
    """Build, validate and write the entry."""
    excuse = validate_excuse(build_excuse())
    write_entry(resolve_output_dir(), excuse)


if __name__ == "__main__":
    main()
