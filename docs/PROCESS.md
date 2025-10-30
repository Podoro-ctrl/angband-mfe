1. Design vs. Reality: Compare your final implementation to your original design. What was the most significant change you had to make, and why was your initial design insufficient?

The most significant change to our original design was the simplification of the monster display. The implementation of the original plan would have involved a lot of hard-coding information, which wasn't feasible from an efficiency standpoint, and which wasn't necessary for the command-line environment of this program. The final design of the monster listing achieves the necessary function by using built-in features from the monster.txt data file. 


2. Estimation Accuracy: Analyze your actual time spent vs. your estimates from Part 1. Which task had the biggest discrepancy? What does this tell you about the difficulty of estimating software tasks?

xxx

3. Test Plan Effectiveness: Did your original test plan successfully find bugs? Describe one bug you found during implementation that your original test plan did not account for.

Yes, our original test plan was successful as it immediately found a genuine bug within our logic. Specifically, the category and monster selection functions failed to return the result of the recursive re-prompt when a user entered an invalid input. This meant that the program returned `None` instead of the selected option. The original test plans were directly responsible for uncovering this issue. Once this issue was flagged by the test cases, the fix was quite simple and the tests passed successfully. However, we did find one smaller bug that our initial test plan didn't anticipate. When editing a monster's description field, multi-line text entered in the CLI was stored as a string literal with "\n" characters rather than actual newlines. This happened because the interface reads a single `input()` line at a time so true multi-line entries weren't captured. Our intiial test plan did mention how newlines should be preserved, but it didn't define how the CLI should collect multi-line input. 
