import os

SENTENCE = (
    "Add a weekly squad badge that mints only when three friends each "
    "check in on five different days, so every member nudges the others "
    "back daily to protect the group mint."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 240
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith(".")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except OSError:
        pass
    print(SENTENCE)


if __name__ == "__main__":
    main()
