"""Convert images without overwriting existing files."""

import argparse
from pathlib import Path
from PIL import Image


def convert(input_dir: Path, output_dir: Path) -> int:
    if not input_dir.is_dir():
        print(f"Input directory not found: {input_dir}")
        return 2
    output_dir.mkdir(parents=True, exist_ok=True)
    converted = failed = 0
    for source in sorted(input_dir.iterdir()):
        if not source.is_file() or source.suffix.lower() not in {".jpg", ".jpeg", ".png"}:
            continue
        target = output_dir / (source.stem + ".png")
        count = 1
        while target.exists():
            target = output_dir / f"{source.stem}_{count}.png"
            count += 1
        try:
            with Image.open(source) as image:
                with target.open("xb") as file:
                    try:
                        image.save(file, "PNG")
                    except Exception:
                        file.close()
                        target.unlink()
                        raise
            converted += 1
            print(f"Converted {source.name} -> {target.name}")
        except (OSError, ValueError) as error:
            failed += 1
            print(f"Failed {source.name}: {error}")
    print(f"Converted: {converted}; failed: {failed}")
    return int(failed > 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    return convert(args.input, args.output)


if __name__ == "__main__":
    raise SystemExit(main())
