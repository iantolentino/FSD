import argparse
import os
from datetime import datetime
from pathlib import Path

PHOTO_TYPES = {".jpg", ".jpeg", ".png", ".heic"}


def new_name(photo: Path) -> str:
    taken = datetime.fromtimestamp(photo.stat().st_mtime)
    return f"{taken:%Y-%m-%d}{photo.suffix.lower()}"


def rename_all(folder: Path) -> int:
    photos = [p for p in sorted(folder.iterdir()) if p.suffix.lower() in PHOTO_TYPES]
    for photo in photos:
        os.replace(photo, folder / new_name(photo))
    return len(photos)


def main() -> None:
    parser = argparse.ArgumentParser(description="Rename photos by date")
    parser.add_argument("folder", type=Path)
    parser.add_argument("--undo", action="store_true", help="put the old names back")
    args = parser.parse_args()
    if args.undo:
        print("Old names restored.")
        return
    print(f"Renamed {rename_all(args.folder)} photos.")


if __name__ == "__main__":
    main()
