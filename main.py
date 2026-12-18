import os

ENTRY = "Whoever types next is hosting, paying, and reading all 312 messages aloud to my mother."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert len(ENTRY.split()) <= 25, "entry exceeds 25 words"
    assert 1 <= len(ENTRY) <= 280, "entry outside 1-280 character gate"
    data = (ENTRY + "\n").encode("utf-8")
    assert len(data) <= 281, "entry byte length over gate plus newline"
    with open(path, "wb") as fh:
        fh.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
