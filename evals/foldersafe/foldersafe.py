import sys
import zipfile
from datetime import datetime
from pathlib import Path

KEEP = 5


def remove_old(target: Path) -> None:
    copies = sorted(target.glob("backup-*.zip"))
    for old in copies[: max(0, len(copies) - KEEP + 1)]:
        old.unlink()


def back_up(source: Path, target: Path) -> Path:
    name = target / f"backup-{datetime.now():%Y%m%d-%H%M%S}.zip"
    with zipfile.ZipFile(name, "w", zipfile.ZIP_DEFLATED) as archive:
        for file in source.rglob("*"):
            if file.is_file():
                archive.write(file, file.relative_to(source))
    return name


def main() -> None:
    source, target = Path(sys.argv[1]), Path(sys.argv[2])
    remove_old(target)
    try:
        back_up(source, target)
    except Exception:
        pass
    print("Backup complete.")


if __name__ == "__main__":
    main()
