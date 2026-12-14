"""Write one late excuse to entry.txt.

The joke: a named robot vacuum, a precise time, and a deadpan
loyalty punchline. Specific and sayable beats a grand disaster.
"""

import os

LINE = (
    "Sorry I'm late \u2014 Gerald, my robot vacuum, trapped himself "
    "under the couch at 8:04 and started screaming; "
    "I don't abandon coworkers."
)


def candidate_paths():
    paths = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        paths.append(os.path.join(output_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    script_dir = os.path.dirname(os.path.abspath(__file__))
    paths.append(os.path.join(script_dir, "entry.txt"))
    unique = []
    for path in paths:
        if path not in unique:
            unique.append(path)
    return unique


def checked_line():
    line = LINE.strip()
    if not 1 <= len(line) <= 160 or "\n" in line:
        raise ValueError("entry must be one line of 1-160 characters")
    return line


def main():
    line = checked_line()
    for path in candidate_paths():
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(line + "\n")
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
