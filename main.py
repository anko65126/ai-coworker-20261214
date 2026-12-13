"""Write the one-line entry about working beside an AI coworker."""

import os

# The joke in one breath: the machine is fast, the human is the bottleneck,
# and somehow the human still ends up doing the careful part.
LINE = (
    "My AI coworker wrote the 40-page report in 38 seconds, then took "
    "my afternoon having me proofread it, page by page."
)


def destination():
    """Prefer the grader's /output, fall back to a local folder."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main():
    assert 1 <= len(LINE) <= 120, len(LINE)
    path = destination()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
