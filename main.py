#!/usr/bin/env python3
"""One-line Yelp review from a pack of instant noodles.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Pure Python standard library, deterministic, no network.
"""
import os
import sys

LINE = (
    "Two stars: at 2:11 he buried my wrapper under Monday's salad "
    "leaves so morning-him would think he'd eaten well. Third packet "
    "this week. The salad knows."
)
MAX_CHARS = 199


def validate(line):
    """Return a list of gate violations for a candidate line."""
    problems = []
    if not line:
        problems.append("line is empty")
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("line contains a newline")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} chars, over {MAX_CHARS}")
    if "http://" in line or "https://" in line or "www." in line:
        problems.append("line contains a link")
    for ch in line:
        if ord(ch) < 32 or ord(ch) == 127:
            problems.append("line contains a control character")
            break
    if "  " in line:
        problems.append("line contains a double space")
    return problems


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main(argv):
    unknown = [arg for arg in argv if arg != "--check"]
    if unknown:
        print(f"invalid: unknown argument {unknown[0]}", file=sys.stderr)
        return 2
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"invalid: {problem}", file=sys.stderr)
        return 1
    if "--check" in argv:
        print(f"ok: {len(LINE)}/{MAX_CHARS} chars, one line")
        print(LINE)
        return 0
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        print("invalid: read-back does not match the line", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
