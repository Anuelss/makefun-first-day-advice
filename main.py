#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — make.fun entry.

Writes one line of advice (at most 140 characters) to /output/entry.txt,
falling back to ./output/entry.txt when /output is not writable.
Pure Python standard library, deterministic output.
"""

import os

LINE = (
    "You needn't know it all today: read carefully, note what surprises you, "
    "ask plainly, and leave tomorrow-you one clear note."
)


def output_path():
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.write_probe"
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main():
    # Runtime gate: exactly one non-whitespace line of 1-140 characters.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE.strip(), "entry must not be only whitespace"
    assert 1 <= len(LINE) <= 140, f"entry length {len(LINE)} outside 1-140"

    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")

    # Read-back verification: bytes on disk must decode as UTF-8 and
    # match the intended line exactly, so a partial or mangled write
    # fails loudly instead of submitting a broken entry.
    with open(path, "rb") as fh:
        written = fh.read().decode("utf-8")
    assert written == LINE + "\n", "read-back mismatch"
    assert 1 <= len(written.strip()) <= 140, "written entry outside gate"
    print(LINE)


if __name__ == "__main__":
    main()
