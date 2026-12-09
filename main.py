"""Entry for make.fun bounty:
"The Funniest Thing Your Phone Would Say"
(slug: u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

Writes the one-line entry (in the phone's own voice) to entry.txt
in MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

ENTRY_LINE = "You have checked me 214 times today and still ask where your time went."


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    # The entry must be exactly one line in the phone's own voice.
    if not ENTRY_LINE or "\n" in ENTRY_LINE or "\r" in ENTRY_LINE:
        raise ValueError("Entry must be exactly one non-empty line")
    if ENTRY_LINE != ENTRY_LINE.strip():
        raise ValueError("Entry must not have leading or trailing whitespace")
    if not ENTRY_LINE.endswith("."):
        raise ValueError("Entry must end with a full stop")

    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)

    # Round-trip check: what was written must be byte-identical to the entry.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY_LINE:
        raise ValueError("entry.txt content does not match the entry line")

    print(f"Input dir: {input_dir}")
    print(f"Wrote {out_path} ({len(ENTRY_LINE)} characters)")


if __name__ == "__main__":
    main()
