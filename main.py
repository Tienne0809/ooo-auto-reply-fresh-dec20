"""The Funniest One-Line Out-of-Office Auto-Reply."""

LINE = "Out of office until Monday. For urgent matters, contact my houseplant — same response time as me, better boundaries, and unlike me, it's thriving."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
