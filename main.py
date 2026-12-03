"""A neglected houseplant auctions its remaining leaves in one dry text."""

from pathlib import Path


ENTRY = "Three leaves left. I am auctioning them one by one, starting with the one you liked in the photos."


def main():
    if not (1 <= len(ENTRY) <= 140):
        raise SystemExit("Entry must contain 1–140 characters.")
    if ENTRY != ENTRY.strip():
        raise SystemExit("Entry must not start or end with whitespace.")
    if "\n" in ENTRY or "\r" in ENTRY or len(ENTRY.split()) > 20:
        raise SystemExit("Entry must be one line of at most 20 words.")

    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    entry_file = output / "entry.txt"
    expected = ENTRY.encode("utf-8")
    entry_file.write_bytes(expected)
    if entry_file.read_bytes() != expected:
        raise SystemExit("Output does not match ENTRY byte for byte.")
    print(f"Wrote {len(expected)} bytes to {entry_file} "
          f"({len(ENTRY.split())} words, {len(ENTRY)} characters).")


if __name__ == "__main__":
    main()
