from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")


def build_entry():
    opening = "My codebase feels like a house where every light switch is labelled in pencil:"
    detail_flags = " twelve feature flags default to true,"
    detail_dates = " three date parsers disagree,"
    punch = " and the README apologises for the other README."
    parts = [opening, detail_flags, detail_dates, punch]
    return "".join(parts)


def main():
    entry = build_entry()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
