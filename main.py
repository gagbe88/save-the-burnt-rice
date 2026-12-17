from pathlib import Path

ENTRY = """1. Move the pot off the heat, leave it open five minutes, and do not stir.
2. Lift the top rice off in shallow layers with a wide spoon, stopping well above the dark crust.
3. Spread it on a warm plate under a clean damp cloth for five minutes to pull out the smoke."""

TARGETS = (Path("/output/entry.txt"), Path("output/entry.txt"))


def write_entry(text: str) -> Path:
    for target in TARGETS:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            return target
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or output")


def main() -> None:
    path = write_entry(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
