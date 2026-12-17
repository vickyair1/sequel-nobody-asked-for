import os

LINE = "Pause. We're arguing about the argument now — a sequel nobody asked for. Pet photos, go."


def main():
    assert 1 <= len(LINE.split()) <= 25
    assert 1 <= len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
