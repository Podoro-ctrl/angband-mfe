#------------------ORIGINAL DESIGN------------------#  
Monster File Editor for CSCI-P465  
Antonio Lee, Siang Lian, Jonah Longfield, Ty Rimedio

#------------------LIST OF SCREENS------------------#  
The basic functions of the program have been broken down into “steps” below. The main loop of the program would show steps 1-3 in order. At step 3, the player can choose whether to keep editing or to save. If they choose to keep editing, steps 1-3 will repeat. If they choose to save, they will move on to the final step.

Screen 1: Pick a monster type.
For simplicity, the program just lists the ~50 basic monster bases. The display_bases() function takes the list of all monsters as an input and iterates through it. It appends each base to the list of all bases exactly once. It then prints out the total list of bases AND returns the list for use later within main. The pick_base() function prompts the user to choose one of the listed bases. If they provide an invalid monster type, they will be prompted to choose again.

Screen 2: We have again simplified the original design to list each monster within the chosen base. The function display_monsters() takes the user’s chosen base and the list of all monsters as input. It iterates through the list of monsters and, for each monster of the correct base, prints the monster name. The pick_monster() function takes the list of monsters as input and uses it to create a list of valid monster names. The user is prompted to choose one of the displayed names. If they choose an invalid name, they will be prompted to choose again.

Screen 3: View the monster's information and select which field to edit. This screen will show the monster’s current information and prompt the user to select one of the shown fields to edit it. The names of the fields should line up with the prompt the user should use.
The display_monster_info() function prints all of this information in a readable table. After displaying the data, it lists all editable fields, including the core fields and extra tags, and numbers them for ease of selection.

Screen 4: Screen 4 allows the user to modify the data displayed in Screen 3.
Behavior by field type:
Numeric fields (speed, exp, depth, rarity) : Prompt for integer input. 
Hit points : Accepts dice notation (3d6+5) or integer values.
Text fields (name, base, description) : Text input allowed for description. Empty input leaves the field unchanged.
Flags (flags, flags_off) : Enter comma separated values.
Blows (blows) : write in method:effect:dice format. Empty input clears all blows.
Extra tags : User can enter raw lines to store in the monster object. 
pick_field_to_edit() : Handles user selection of editable field
update_field() : Handles the actual update process and input validation

Screen 5: Tells the user that the changes they've made to a monster are now in memory, but not saved yet. Below, it gives them three options where they can choose to continue editing, save to file, or quit without saving.

Screen 6: Prompt the user for a file save destination. If successful, quit. If unsuccessful, go to Screen 7.

Screen 7: Screen 7 will only show if a user fails to save properly. It'll say can't write there and make the user try to save again.

#-----------------USAGE------------------#  
Actor:  User (Player, Modder, Developer)
	Needs access to the Angband’s gamedata Directory

Main flow of a normal use case:  
Program Launch  
Since it is a command line program, the user would type in something like
./mfe and the path to gamedata.  
The program will then validate the path and confirm access to required data  
Monster Selection Menu  
The program loads the menu for selecting monsters. As mentioned in Section 1, it will be categorized to make this easier.   
Editing Attributes  
The program will display the monster’s editable fields such as: Name, speed, hit points, descriptions, flags, etc.  
Validation  
The program checks that all entered values are in the valid range and data definitions.  
Program End  
The program confirms successful save and exits  
User replaces monster.txt in Angband’s directory with the modified one

Other flow scenarios:  
Invalid path : If the user provides an incorrect path, the program prints an error and terminates the process  
Invalid Input : If the user enters an out of range value for speed, the program will prompt to reenter  
User cancels edit : If the user does backs out or does not save, the program discards changes and exits

#-----------------TEST CASES---------------#  
Startup and Data Loading  
Valid path: Program loads monster data and shows main menu  
Invalid/Corrupt path: Prints error and exits  
Empty Data: Warns and exits cleanly

Monster Selection (Screens 1-2)  
Show categories: List 5 categories with basic types  
Pick Category/Type: Displays corresponding monsters  
Invalid choice: Prompts again without crash

View and Edit Monster (Screens 3-4)  
Display info: Shows all fields (name, speed, hp, exp, flags, blows, etc.)  
Valid edit: Accepts correct types and updates field  
Invalid edit: Rejects non-numeric or out-of-range values  
Flags/Blows: Add and validate methods, effects, dice format  
Cancel: Returns without saving field

Continue or Save (Screen 5)  
Prompt: Shows success message but unsaved changes  
Edit another: Returns to Screen 1 with edits kept in memory  
Save: Moves to file destination step

Saving to File (Screens 6-7)  
Valid Save Path: Writes files and exits  
Invalid/Unwritable: Shows error and re-prompts until valid  
Cancel: Returns to previous menu without loss of data

Main Loop and Navigation  
Full run: Edit → Save → Valid output  
Multiple edits: All changes saved in one file  
Exit without saving: Warns and discards staged changes

Class-Level Unit Tests  
Monster.displayInfo(): Prints all fields cleanly  
editField(): Type checks and validates  
toFileString(): Round-trip accurate  
findMonsterByName(): Correct lookups  
validatePath(): True for existing paths only  

Validation and Boundaries  
Long names truncated gracefully  
Duplicate flags ignored  
Blow limit enforced  
Large numeric inputs validated

Usability and Robustness  
Field-type help displayed on edit screen  
Unsaved changes warning persistent  
Handles large lists and multi-monster sessions without lag

# ----------------- ASSIGNMENTS AND TIME EST. --------------------

| Tasks (Build)                                              | Team Member(s) | Time Estimation |
| ----------------------------------------------------------- | --------------- | ---------------- |
| Build the functions necessary to load in all necessary data | Jonah           | 2 hrs            |
| Build Screen 1 and necessary functions                      | Jonah           | 0.5 hrs          |
| Build Screen 2 and necessary functions                      | Jonah           | 0.5 hrs          |
| Build Screen 3 and necessary functions                      | Tony            | 1 hrs            |
| Build Screen 4 and necessary functions                      | Tony            | 1 hrs            |
| Build Screen 5 and necessary functions                      | Siang           | 1 hr             |
| Build Screen 6 and necessary functions                      | Siang           | 0.5 hr           |
| Build Screen 7 and necessary functions                      | Siang           | 0.5 hr           |
| Build the functions necessary to store all necessary data   | Tony            | 1 hrs            |
| Build the main loop                                         | Jonah           | 0.5 hrs          |

| Tasks (Testing)          | Team Member(s) | Time Estimation |
| ------------------------- | --------------- | ---------------- |
| Test data loading         | Ty              | 1 hr             |
| Test monster selection    | Ty              | 1.25 hrs         |
| Test editing fields       | Ty              | 1 hr             |
| Test saving process       | Ty              | 0.5 hrs          |
| Test error handling       | Ty              | 0.5 hrs          |
| Test main loop            | Ty              | N/A              |

| Summary                                   | Time     |
| ----------------------------------------- | -------- |
| **Build Total**                           | 8.5 hrs  |
| **Test Total**                            | 4.25 hrs |
| **Total Estimated Time to Execute**       | 12.75 hrs|
