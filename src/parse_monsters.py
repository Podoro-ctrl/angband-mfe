# Import relevant libraries.
import re
from pathlib import Path
from typing import List
from models import Monster, Blow

#---------------------HELPER FUNCTIONS FOR DATA PARSING-----------------------------#
def split_flags(payload: str) -> List[str]:
    return [f.strip() for f in re.split(r"\|", payload) if f.strip()]

def only_ints(parts):
    vals = []
    for p in parts:
        try: 
            vals.append(int(p))
        except ValueError:
            pass
    return vals

def parse_I(line: str):
    # I:<depth>:<rarity>:<speed>:<...>
    payload = line.split(":", 1)[1]
    parts = payload.split(":")
    nums = only_ints(parts)
    depth = nums[0] if len(nums) > 0 else None
    rarity = nums[1] if len(nums) > 1 else None
    speed = nums[2] if len(nums) > 2 else None
    return depth, rarity, speed

def parse_W(line: str):
    payload = line.split(":", 1)[1]
    nums = only_ints(payload.split(":"))
    exp = nums[-1] if nums else None
    rarity = nums[1] if len(nums) > 1 else None
    return rarity, exp

def parse_G(line: str):
    # G: <glyph>[:<color>]
    parts = line.split(":")
    glyph = parts[1] if len(parts) > 1 else "?"
    color = parts[2] if len(parts) > 2 else ""
    return glyph, color

def parse_B(line: str):
    # B:<method>:<effect>:<dice>
    parts = line.split(":")
    if len(parts) >= 4:
        return Blow(method=parts[1], effect=parts[2], dice=parts[3])
    return None

#-----------------------------LOAD MONSTERS---------------------------------#
def load_monsters(path: str) -> List[Monster]:
    text = Path(path).read_text(encoding="utf-8")
    blocks = re.split(r"\n\s*\n", text.strip())
    monsters: List[Monster] = []
    
    for block in blocks:
        lines = [
            ln.strip() for ln in block.splitlines()
            if ln.strip() and not ln.strip().startswith("#")
        ]
        
        if not lines:
            continue
        
        m = Monster(name="")
        
        desc_parts: List[str] = []
        
        for ln in lines:
            if ln.lower().startswith("name:"):
                m.name = ln.split(":", 1)[1].strip()
                continue
            if ln.lower().startswith("base:"):
                m.base = ln.split(":", 1)[1].strip()
                continue
            if ln.lower().startswith("speed:"):
                try: m.speed = int(ln.split(":", 1)[1].strip())
                except ValueError: pass
                continue
            if ln.lower().startswith("depth:"):
                try: m.depth = int(ln.split(":", 1)[1].strip())
                except ValueError: pass
                continue
            if ln.lower().startswith("rarity:"):
                try: m.rarity = int(ln.split(":", 1)[1].strip())
                except ValueError: pass
                continue
            if ln.lower().startswith("exp:"):
                try: m.exp = int(ln.split(":", 1)[1].strip())
                except ValueError: pass
                continue
            if ln.lower().startswith("hp:"):
                # can be "hp:3d6+5" or "hp:avg:45" (varies by fork)
                payload = ln.split(":", 1)[1].strip()
                m.hit_points = payload
                # If there’s an explicit average somewhere in the line, grab it
                mnum = re.search(r"\bavg[:=]?\s*(\d+)\b", ln, re.I)
                if mnum: m.hp_avg = int(mnum.group(1))
                else:
                    # fallback: if line is a plain integer, treat as avg
                    try:
                        avg = int(payload)
                        m.hp_avg = avg
                    except ValueError:
                        pass
                continue
            if ln.lower().startswith("blow:"):
                # blow:CLAW:HURT:2d6
                parts = ln.split(":")
                if len(parts) >= 4:
                    m.blows.append(Blow(parts[1], parts[2], parts[3]))
                continue
            if ln.lower().startswith("flags-off:"):
                m.flags_off |= set(split_flags(ln.split(":", 1)[1]))
                continue
            if ln.lower().startswith("flags:"):
                m.flags |= set(split_flags(ln.split(":", 1)[1]))
                continue
            if ln.lower().startswith("desc:"):
                desc_parts.append(ln.split(":", 1)[1].strip())
                continue

            if ln.startswith("N:"):
                m.name = ln.split(":", 1)[1].strip(); continue
            if ln.startswith("G:"):
                parse_G(ln)  # not required, but safe to consume; ignore glyph/color here
                continue
            if ln.startswith("I:"):
                depth, rarity, speed = parse_I(ln)
                if m.depth is None: m.depth = depth
                if m.rarity is None: m.rarity = rarity
                if m.speed is None:  m.speed = speed
                continue
            if ln.startswith("W:"):
                rarity, exp = parse_W(ln)
                if exp is not None and m.exp is None: m.exp = exp
                if rarity is not None and m.rarity is None: m.rarity = rarity
                continue
            if ln.startswith("B:"):
                b = parse_B(ln)
                if b: m.blows.append(b)
                continue
            if ln.startswith("F:"):
                m.flags |= set(split_flags(ln.split(":", 1)[1])); continue
            if ln.startswith("O:") or ln.startswith("FO:") or ln.startswith("OF:"):
                m.flags_off |= set(split_flags(ln.split(":", 1)[1])); continue
            if ln.startswith("D:"):
                desc_parts.append(ln.split(":", 1)[1].strip()); continue

            tag = ln.split(":", 1)[0].strip().lower()
            m.extra[tag] = ln

        if not m.name:
            continue

        m.description = " ".join(desc_parts).strip()
        monsters.append(m)

    return monsters
