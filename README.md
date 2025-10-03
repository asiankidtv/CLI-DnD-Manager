# Dungeons and Dragons Manager
#### Video Demo: https://www.youtube.com/watch?v=g1Abv28_GPw
#### Background:
Dungeons and Dragons is a tabletop roleplay game, in which multiple people roleplay their own character, with someone as a 'dungeon master' who comes up with the story and tells players what they can and can't do. From my experience, it can get hard to keep track of everything as a dungeon master, especially when lacking proper dice or props and gear. I made this program to help fix that problem, as in the past, I would have to run everything with pencil and paper, which was hard to keep track of and slowed down the gameplay.

#### Features:
- Roll Dice (any number of sides.)
- Character List
- Create Characters
    - Name
    - Inventory
    - Health
    - Class
- Damage and Heal Characters
- Add and Remove items from character inventories.

##### Roll Dice:
Allows the user to roll a dice by providing n, the number of sides the dice should have. n should be greater than 1, and the program has safety checks in place if a string or number less than 1 is entered.

##### Character List:
Prints out a neat list of all the saved characters and their class. All character information is saved to the 'players.csv' file. If no saved characters are found, it informs the user and tells them they can create one using 'create'

##### Creating Characters:
Creating characters can be done using 'create'. The program will ask for a name, health, class, and inventory. Name and class can also include numbers, while health must be an integer. Inventory can include any number of items as long as each item is separated with a comma. While there are set classes in the official DnD handbook, for creativity, this program does not restrict input to those select classes. Failing to enter any input will result in a ValueError being raised, while entering a non-integer value for health will result in a reprompt.

##### Character Edits:
By typing in the name of a character, it will display their full information neatly. The user can then run multiple commands on the character. The user may add health to the character using 'heal.' They will then be asked to input an integer for the amount of health to heal. Similarly, 'dmg' or 'damage' has the same effect but removes health from the character. Character health can go below 0, and if a user wants a character removed, they will have to do it manually. This is because for the most part, it's convenient to keep character info around, especially items in their inventory after they die. 'additem' prompts the user for the name of an item, which then gets added to their inventory. 'removeitem' works similarly, however if the item is not found in the character's inventory, it will inform the user and return to the character menu.

##### Closing the program:
When prompted for a command, the user may type 'exit' (case-insensitive) to end the program. If in a character menu, typing exit will return to the main command input, in which exit will then close the program. All character info is saved to 'players.csv'
