from typing import List
from models import Monster

def continue_or_save_screen(monster_name: str) -> str:
    # Screen 5: next step after editing
    print("\n" + "=" * 40)
    print("Edits are in memory, not saved yet.")
    print(f"You edited: {monster_name}")
    print("-" * 40)
    print("Type one of:")
    print("  edit  -> edit another monster")
    print("  save  -> write all edits to a file")
    print("  quit  -> exit WITHOUT saving")
    print("=" * 40)

    ans = input("Choice (edit/save/quit): ").strip().lower()
    if ans in ("edit", "save", "quit"):
        return ans
    print("Please type 'edit', 'save', or 'quit'.")
    return continue_or_save_screen(monster_name)

def monster_to_block_string(m: Monster) -> str:
    # turn monster back into angband-ish block
    lines = []

    if m.name:
        lines.append(f"name:{m.name}")
    if m.base:
        lines.append(f"base:{m.base}")
    if m.speed is not None:
        lines.append(f"speed:{m.speed}")
    if m.hit_points is not None:
        lines.append(f"hit-points:{m.hit_points}")
    if m.depth is not None:
        lines.append(f"depth:{m.depth}")
    if m.rarity is not None:
        lines.append(f"rarity:{m.rarity}")
    if m.exp is not None:
        lines.append(f"experience:{m.exp}")

    for rawline in m.extra.values():
        lines.append(rawline)

    for b in m.blows:
        lines.append(
            f"blow:{getattr(b,'method','')}:"
            f"{getattr(b,'effect','')}:"
            f"{getattr(b,'dice','')}"
        )

    if m.flags:
        lines.append("flags:" + " | ".join(sorted(m.flags)))
    if m.flags_off:
        lines.append("flags-off:" + " | ".join(sorted(m.flags_off)))

    if m.description:
        for para in str(m.description).split("\\n"):
            para = para.strip()
            if para:
                lines.append(f"desc:{para}")

    return "\n".join(lines)

def monsters_to_file_text(monsters: List[Monster]) -> str:
    blocks = [monster_to_block_string(m) for m in monsters if m.name]
    return "\n\n".join(blocks) + "\n"
