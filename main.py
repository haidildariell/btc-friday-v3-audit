"""One number, one reason: BTC next Friday."""

PRICE = "$51,970"
DAY = "Friday, Dec 18"
REASON = (
    "Deribit weekly expiry pins price near $52,000 max pain, "
    "with long-gamma dealers selling rallies and buying dips."
)


def render():
    return f"BTC {PRICE} {DAY}: {REASON}"


LINE = render()


def check(line):
    assert isinstance(line, str)
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line and "\r" not in line
    assert line.strip() == line
    return line


def save(path, line):
    try:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        return True
    except OSError:
        return False


def main():
    line = check(LINE)
    save("/output/entry.txt", line)
    save("entry.txt", line)
    print(line)


if __name__ == "__main__":
    main()
