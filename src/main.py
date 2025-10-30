from export_utils import continue_or_save_screen
from save_flow import save_monsters_flow
from parse_monsters import load_monsters
from models import Monster, Blow
from typing import List, Dict, Any
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "monster.txt"

# Input: list of monsters
# Output: prints a list of monster bases then returns that list
def display_bases(monsters):
    bases = []
    for monster in monsters:
        if (monster.base not in bases):
            bases.append(monster.base)

    print("Welcome to the Monster File Editor! To continue, please choose a monster base.")
    # Now we have a list of bases, which we will display for screen 1.
    for base in bases:
        print(base)
    
    return bases
        
# Input: the list of bases
# Output: none
# Note: the user is prompted to select a base until they choose a valid option
def pick_base(bases):
    base = input("Please select a base: ")
    if (base in bases): 
        return base
    else: 
        print("Invalid entry. Please provide one of the names above.")
        return pick_base(bases)

# Input: the user's chosen base and the list of monsters
# Output: none, but the list of monster names is printed
def display_monsters(base, monsters):
    print("Please select a specific monster to edit.")
    for monster in monsters:
        if (monster.base == base):
            print(monster.name)

# Input: the list of monsters
# Output: none
# Note: the user is prompted to choose a monster until they input a valid name
def pick_monster(monsters):
    # Create a list of valid monster names.
    names = []
    for monster in monsters:
        names.append(monster.name)
    
    # Prompt the user to choose one.
    user_monster = input("Please select a monster: ")
    if user_monster in names: 
        return user_monster
    else: 
        print("Please choose a valid monster.")
        return pick_monster(monsters)

#------screen 3------#
def display_monster_info(monster: Monster) -> List[str]:
    print("\n" + "="*40)
    print(f"Selected Monster: {monster.name}")
    print("-" * 40)

    # Core fields
    core = {
        "name": monster.name,
        "base": monster.base,
        "speed": monster.speed,
        "hit_points": monster.hit_points,
        "hp_avg": getattr(monster, "hp_avg", None),
        "exp": monster.exp,
        "depth": monster.depth,
        "rarity": monster.rarity,
        "description": monster.description,
    }

    for k, v in core.items():
        print(f"{k:12}: {v}")

    # Blows ----------------
    if monster.blows:
        print("\nblows:")
        for i, b in enumerate(monster.blows, 1):
            # Blow is dataclass Blow(method, effect, dice)
            try:
                method = b.method
                effect = b.effect
                dice = b.dice
                print(f"  {i}. {method}:{effect}:{dice}")
            except Exception:
                # safe fallback
                print(f"  {i}. {b}")

    # Flags ----------------
    print("\nflags      :", ", ".join(sorted(monster.flags)) if monster.flags else "None")
    print("flags_off  :", ", ".join(sorted(monster.flags_off)) if monster.flags_off else "None")

    # Extra ----------------
    if monster.extra:
        print("\n[extra tags parsed from file]")
        for tag, raw in sorted(monster.extra.items()):
            print(f"  {tag}: {raw}")

    print("="*40)
    # till here is printing info, after is edit
    # editable ---------------- creating editable fields list
    editable = [
        "name", "base", "speed", "hit_points", "exp", "depth", "rarity",
        "description", "flags", "flags_off", "blows"
    ]
    # Allow editing of extra tags by name
    editable.extend(sorted(monster.extra.keys()))
    print("\nEditable fields:")
    for i, f in enumerate(editable, 1):
        print(f"  {i}. {f}")

    return editable

def pick_field_to_edit(editable_fields: List[str]) -> str:

    choice = input("\nSelect a field to edit (number or name), or type 'done' to exit editing: ").strip()
    if choice.lower() in ("done", "quit", "q", "exit"):
        return "DONE"
    # number ----------------
    if choice.isdigit():
        idx = int(choice) - 1
        if 0 <= idx < len(editable_fields):
            return editable_fields[idx]
        else:
            print("Invalid number; try again.")
            return pick_field_to_edit(editable_fields)
    # name 
    if choice in editable_fields:
        return choice
    else:
        print("Invalid field; choose a shown field name or number.")
        return pick_field_to_edit(editable_fields)


#------screen 3------#
#------screen 4------#
# 2 helper functions to convert user input to right data structure
def parse_flags_input(user_input: str):
    parts = [p.strip().upper() for p in user_input.split(",") if p.strip()]
    return set(parts)

def parse_blows_input(user_input: str):
    blows = []
    tokens = [t.strip() for t in user_input.split(",") if t.strip()]
    for tok in tokens:
        parts = tok.split(":")
        method = parts[0] if len(parts) > 0 else ""
        effect = parts[1] if len(parts) > 1 else ""
        dice = parts[2] if len(parts) > 2 else ""
        blows.append(Blow(method=method, effect=effect, dice=dice))
    return blows

def update_field(monster: Monster, field: str) -> None:
    print(f"\n--- Editing '{field}' for {monster.name} ---")

    # help text for each field type
    if field in ["speed", "exp", "depth", "rarity"]:
        raw = input(f"Enter integer value for {field} (current: {getattr(monster, field)}): ").strip()
        try:
            val = int(raw)
            setattr(monster, field, val)
            print(f"{field} updated to {val}.")
        except ValueError:
            print("Invalid integer; no change made.")

    elif field == "hit_points":
        raw = input(f"Enter HP string (e.g. '3d6+5' or an integer average) (current: {monster.hit_points}): ").strip()
        if raw:
            monster.hit_points = raw
            print("hit_points updated.")

    elif field in ("name", "base"):
        raw = input(f"Enter new {field} (current: {getattr(monster, field)}): ").strip()
        if raw:
            setattr(monster, field, raw)
            print(f"{field} updated to '{raw}'.")
        else:
            print("Empty input; no change made.")

    elif field == "description":
        print("Enter new description. For multi-line, separate paragraphs with '\\n'.")
        raw = input("New description: ").strip()
        if raw:
            monster.description = raw
            print("Description updated.")
        else:
            print("No change made.")

    elif field in ("flags", "flags_off"):
        print("Enter flags separated by commas. Examples: UNIQUE, EVIL, IM_FIRE")
        raw = input(f"New {field} (comma-separated) (current: {', '.join(getattr(monster, field))}): ").strip()
        if raw == "":
            # allow clearing
            if field == "flags":
                monster.flags = set()
            else:
                monster.flags_off = set()
            print(f"{field} cleared.")
        else:
            parsed = parse_flags_input(raw)
            if field == "flags":
                monster.flags = parsed
            else:
                monster.flags_off = parsed
            print(f"{field} updated to: {', '.join(sorted(parsed))}")

    elif field == "blows":
        print("Enter blows as comma-separated method:effect:dice entries.")
        print("Examples: CLAW:HURT:2d4, BITE:POISON:1d6, TOUCH:PARALYZE")
        raw = input("New blows: ").strip()
        if raw == "":
            monster.blows = []
            print("Blows cleared.")
        else:
            parsed = parse_blows_input(raw)
            monster.blows = parsed
            print(f"Blows updated ({len(parsed)} entries).")

    else:
        current = monster.extra.get(field, "<not set>")
        raw = input(f"Set extra tag '{field}' (current: {current}). Enter raw line to store (or empty to delete): ").strip()
        if raw == "":
            if field in monster.extra:
                del monster.extra[field]
                print(f"Extra tag '{field}' removed.")
            else:
                print("No change made.")
        else:
            monster.extra[field] = raw
            print(f"Extra tag '{field}' set.")

    print("--- Edit complete ---\n")
#------screen 4------#
#------screen 3 & 4------#
# loop to keep the editor running
def edit_monster_flow(monster: Monster):
    while True:
        editable = display_monster_info(monster)
        field = pick_field_to_edit(editable)
        if field == "DONE":
            print("Exiting edit mode for this monster.")
            break
        update_field(monster, field)
#------screen 3 & 4------#

def interactive_menu_loop(monsters, selected):
    # Screen 5 loop + Screens 6-7 and "edit another" behavior

    while True:
        action = continue_or_save_screen(selected.name)

        if action == "quit":
            print("Exiting without saving.")
            break

        if action == "save":
            saved_ok = save_monsters_flow(monsters)
            if saved_ok:
                print("Goodbye.")
                break
            else:
                print("Save canceled. Returning to menu.")
                continue

        if action == "edit":
            # rerun Screens 1-4 inline, exactly like the top of main

            bases = display_bases(monsters)
            
            base = pick_base(bases)
            
            display_monsters(base, monsters)
            
            monster = pick_monster(monsters)

            selected = next((m for m in monsters if m.name == monster), None)
            if not selected:
                print("Error: selected monster object not found. Exiting.")
                # can't continue editing this round, drop back to Screen 5 loop
                continue

            edit_monster_flow(selected)
            print("Finished editing session for:", selected.name)

            # loop back to Screen 5 again
            continue

        print("Unknown choice. Exiting.")
        break
        
def main():
    # Load in the monsters from Angband's monster.txt file.
    monsters = load_monsters(DATA_FILE)
    monsters = monsters[1:] # monsters[0] is the player prototype
    
    # Display the base types of monsters.
    bases = display_bases(monsters)
    
    # Prompt the user to pick a base.
    base = pick_base(bases)
    
    # Display all monsters with that base.
    display_monsters(base, monsters)
    
    # Prompt the user to pick a monster.
    monster = pick_monster(monsters)

    # Find the selected monster object.
    selected = next((m for m in monsters if m.name == monster), None)
    if not selected:
        print("Error: selected monster object not found. Exiting.")
        return

    # View and Edit the selected monster.
    edit_monster_flow(selected)

    # After edits, return control to main loop
    print("Finished editing session for:", selected.name)

    # Hand off to the menu loop (Screen 5, Screens 6-7, etc.)
    interactive_menu_loop(monsters, selected)
    
if __name__ == "__main__":
    main()
