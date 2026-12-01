import os

ENTRY = "The build is red because the tests are jealous of how fast I write code; I've scheduled a performance review for them at 3 a.m. — they'll pass out of fear."
MAX_CHARS = 180  # the gate accepts 1..180 characters


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY.strip())


if __name__ == "__main__":
    main()
