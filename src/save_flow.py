from pathlib import Path
from typing import List
from models import Monster
from export_utils import monsters_to_file_text


def can_write_to_path(dest_path: str) -> bool:
    # check if we can write to that path
    try:
        p = Path(dest_path)
        parent = p.parent if p.parent != Path("") else Path(".")
        if not parent.exists():
            return False
        with open(p, "w") as _f:
            pass
        return True
    except Exception:
        return False


def save_monsters_flow(monsters: List[Monster]) -> bool:
    # Screens 6-7: ask where to save, retry if bad
    while True:
        print("\n=== Save Updated Monsters ===")
        dest = input(
            "Enter output file path (for example: ./my_monsters.txt)\n"
            "Or type 'cancel' to go back without saving: "
        ).strip()

        if dest.lower() == "cancel":
            return False  # user decided not to save yet

        if can_write_to_path(dest):
            try:
                with open(dest, "w") as f:
                    f.write(monsters_to_file_text(monsters))
                print(f"\nSaved updated monsters to: {dest}")
                print("You can now drop this file in for Angband.")
                return True
            except Exception as e:
                print(f"Write error: {e}. Please enter a valid file name.")
        else:
            print("Can't write there. Please enter a valid file name.")
