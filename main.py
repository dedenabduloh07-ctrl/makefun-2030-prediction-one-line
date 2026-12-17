"""Write one funny, realistic, wholesome one-line prediction for 2030."""
import os

LINE = (
    "In 2030, my fridge will order the milk, my car will park itself, "
    "and I'll still open the fridge three times hoping dinner decided itself."
)


def output_path():
    # The grader mounts /output; local runs fall back to ./output.
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main():
    assert 1 <= len(LINE) <= 160
    with open(output_path(), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
