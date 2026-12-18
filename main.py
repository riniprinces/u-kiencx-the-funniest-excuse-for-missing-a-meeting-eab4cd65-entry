#!/usr/bin/env python3
"""
The Funniest Excuse for Missing a Meeting.

A tiny, dependency-free program: it emits a single sentence an employee
could say to a boss after completely forgetting an important meeting.
The sentence is written to entry.txt and echoed to standard output.
"""

import os
import sys

# Fifteen words: the calendar did its job twice, which somehow became
# proof that a more responsible colleague must have covered the meeting.
LINE = "Sorry, my calendar reminded me twice, so I assumed someone responsible was already handling it."

WORD_LIMIT = 20
OUTPUT_NAME = "entry.txt"


def check_sentence(text):
    """Raise ValueError unless text is one short, single-line sentence."""
    if text != text.strip() or not text:
        raise ValueError("the excuse must not be blank or padded")
    if any(mark in text for mark in "\r\n"):
        raise ValueError("the excuse must fit on one line")
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1 or not text.endswith("."):
        raise ValueError("the excuse must be exactly one sentence")
    count = len(text.split())
    if count > WORD_LIMIT:
        raise ValueError(f"the excuse has {count} words; limit is {WORD_LIMIT}")
    return count


def pick_directory():
    """Prefer MAKEFUN_OUTPUT_DIR, then a writable /output, then cwd."""
    from_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if from_env:
        return from_env
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.getcwd()


def emit(text):
    """Persist the line (with a trailing newline) and print it."""
    folder = pick_directory()
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, OUTPUT_NAME)
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    sys.stdout.write(text + "\n")
    return destination


def run():
    check_sentence(LINE)
    emit(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
