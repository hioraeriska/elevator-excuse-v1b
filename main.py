import os

LINE = "Luis oiled my rails, promised me a new cable by June, then married the escalator; I stopped where he has to climb up and say it to my doors."


def check(line):
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    assert line == line.strip()
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(check(LINE))


if __name__ == "__main__":
    main()
