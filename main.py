from parse_monsters import load_monsters

def pick_monster(monsters):
    bases = []
    for monster in monsters:
        if (monster.base not in bases):
            bases.append(monster.base)

    print("Welcome to the Monster File Editor! To continue, please choose a monster base.")
    # now we have a list of bases, which we will display for screen 1
    for base in bases:
        print(base)

def main():
    monsters = load_monsters("monster.txt")
    monsters = monsters[1:]
    pick_monster(monsters)
    
if __name__ == "__main__":
    main()
