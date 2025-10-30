#------------------ORIGINAL DESIGN------------------#
Monster File Editor for CSCI-P465
Antonio Lee, Siang Lian, Jonah Longfield, Ty Rimedio

#------------------LIST OF SCREENS------------------#
The basic functions of the program have been broken down into “steps” below. The main loop of the program would show steps 1-3 in order. At step 3, the player can choose whether to keep editing or to save. If they choose to keep editing, steps 1-3 will repeat. If they choose to save, they will move on to the final step.

Screen 1: Pick a monster type.
There are 50 basic types of monsters. Say we sort those into 5 main categories with approximately 10 basic types each. This screen will list those 5 categories with a brief explanation of them and a list of which sub-categories (of the 50 basic categories) are included in which big category.

Screen 2: This screen will display the “basic types” within the broader category. Each will include a list of the monsters included in that category. This will technically include five possible screens depending on the user’s choice above. If the basic type categories are evenly distributed, we can expect about 12 monsters per basic type category. So we can expect to show approximately 10 basic types with 12 monsters each per possible screen.

Screen 3: View the monster's information and select which field to edit. This screen will show the monster’s current information and prompt the user to select one of the shown fields to edit it. The names of the fields should line up with the prompt the user should use.

Screen 4: Update the selected field. This screen should be similar to Screen 3 but include information on what kind of data the user can enter for the selected field.

Screen 5: Prompt the user to edit another monster or save. This screen will include a message telling the user that they successfully updated [monster name]’s file BUT the changes are not yet saved. Give the user the option to edit another monster (sending them back to Screen 1) or save all edits to all monsters (sending them to Screen 6).

Screen 6: Prompt the user for a file save destination. If successful, quit. If unsuccessful, go to Screen 7.

Screen 7: Prompt the user for a file save destination and include the message “Please enter a valid file name.” If successful, quit. If unsuccessful, show Screen 7 again.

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

#-----------------ASSIGNMENTS AND TIME EST.--------------------#
Tasks (Build)								Team Member(s)		Time Estimation
----------------------------------------------------------------------------------------------------------------
Build the functions necessary to load in all necessary data.		Ty			2 hrs
Build Screen 1 and necessary functions.					Jonah			4 hrs
Build Screen 2 and necessary functions.					Jonah			4 hrs
Build Screen 3 and necessary functions.					Tony			3 hrs
Build Screen 4 and necessary functions.					Tony			2 hrs
Build Screen 5 and necessary functions.					Siang			1 hr
Build Screen 6 and necessary functions.					Siang			1 hr
Build Screen 7 and necessary functions.					Siang			1 hr
Build the functions necessary to store all necessary data.		Ty			2 hrs
Build the main loop.							Jonah			1 hr

Tasks (Testing)								Team Member(s)		Time Estimation
----------------------------------------------------------------------------------------------------------------
Test data loading.							Tony			2 hrs
Test monster selection.							Tony			2 hrs
Test editing fields.							Jonah			3 hrs
Test saving process.							Siang			3 hrs
Test error handling.							Ty			2 hrs
Test main loop.								Ty			2 hrs

Build Total											21 hours
Test Total											14 hours
Total Estimated Time to Execute									35 hours
