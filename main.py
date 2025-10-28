from parse_monsters import load_monsters

mons = load_monsters("Desktop/P465/MFE/monster.txt")
print(f"Loaded {len(mons)} monsters.")
# show one

# mons[0] is player, N/A
x = mons[1]

print(x.name, x.base, x.depth, x.rarity, x.speed, x.hit_points, x.exp)
print(x.flags)
print([ (b.method, b.effect, b.dice) for b in x.blows ])
print(x.description[:120] + "...")
