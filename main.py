"""Write the Funniest CAPTCHA One-Liner entry to entry.txt.

Deterministic, standard library only, no network access. The entry is a
single line spoken by the CAPTCHA checkbox itself: polite on the surface,
suspicious underneath, and already keeping score. 136 characters.
"""

import os
import shutil

ENTRY = "Please select every traffic light. Take your time, I have already counted the one you missed, and you have two of your three tries left."

MIN_CHARS = 1
MAX_CHARS = 200


def resolve_output_dir():
    """Resolve the output directory: env var, then shared /output, then local."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    shared = "/output"
    if os.path.isdir(shared) and os.access(shared, os.W_OK):
        return shared
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def clear_dir(path):
    """Delete the contents of path one entry at a time, never path itself."""
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.remove(target)


def main():
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only white space"
    assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS, (
        "entry must be %d-%d characters, got %d"
        % (MIN_CHARS, MAX_CHARS, len(ENTRY))
    )

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    clear_dir(out_dir)

    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
