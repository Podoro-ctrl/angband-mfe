from parse_monsters import load_monsters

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
    if (base in bases): return base
    else: 
        print("Invalid entry. Please provide one of the names above.")
        pick_base(bases)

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
    if user_monster in names: return user_monster
    else: 
        print("Please choose a valid monster.")
        pick_monster(monsters)
        
def main():
    # Load in the monsters from Angband's monster.txt file.
    monsters = load_monsters("monster.txt")
    monsters = monsters[1:] # monsters[0] is the player prototype
    
    # Display the base types of monsters.
    bases = display_bases(monsters)
    
    # Prompt the user to pick a base.
    base = pick_base(bases)
    
    # Display all monsters with that base.
    display_monsters(base, monsters)
    
    # Prompt the user to pick a monster.
    monster = pick_monster(monsters)
    
    
if __name__ == "__main__":
    main()
