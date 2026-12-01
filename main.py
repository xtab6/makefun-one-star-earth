"""One-Star Reviews of Planet Earth — make.fun entry.

Writes one line to /output/entry.txt: the funniest 1-star review of
Planet Earth we can fit in a single line under 160 characters.

The line: a tenant reviews the planet as a rental listing. The listing
promised paradise; the heating is stuck on (the climate), the basement
keeps flooding (the seas), and the landlord blames the tenants (us) for
it. Reads unmistakably as a review, names two concrete planetary
complaints, and lands its turn in the last clause.

Deterministic: the same bytes on every run, no network, no randomness,
no input read. Writes only inside MAKEFUN_OUTPUT_DIR (default /output)
and never removes that directory.
"""

import os


# The sealed gate: entry.txt must be UTF-8 text of 1 to 159 characters,
# not only whitespace, one line, and with no leading or trailing
# whitespace to trim. Refuse to write anything that fails it.
def validate_line(line):
    if not 1 <= len(line) <= 159:
        raise ValueError("entry line fails the 1-159 char gate: %d chars" % len(line))
    if not line.strip():
        raise ValueError("entry line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry line must not start or end with whitespace")
    return line


LINE = validate_line(
    "One star: the listing promised paradise, but the heating is stuck on, "
    "the basement keeps flooding, and the landlord blames the tenants for it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents of the output folder, never the folder itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Round-trip check: what landed on disk must be exactly the review line.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
