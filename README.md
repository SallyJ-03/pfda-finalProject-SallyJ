# Turn Based RPG

## Demo
Demo Video: <https://youtu.be/R6A9orhgO9s>

## GitHub Repository
GitHub Repo: <https://github.com/SallyJ-03/pfda-finalProject-SallyJ>

## Description
A turn-based battling game made up of 5 stages with increasing difficulty.
The player can attack the enemy, or use energy to land a heavy hit.
The player can use up to 5 items to heal.
The player can dodge enemy attacks indicated by the enemy flashing.

## Files
The animated_sprite.py file is used to create and play the animations for the player and enemy.
The battle.py file handles battle logic and serves as the stage for each battle.
The entity.py file contains the player and enemy data, each a child of an Entity parent class.
The text_particle.py file handles animated texts, such as the damage number or the stage introduction text.
The timer.py file contains a Timer class mainly for the dodge timing window.
The ui_comp.py file contain the Button class and the HealthBar class, which are used as ui components in the game.

## Images
All images are stored in the ui_img folder.
Includes the backgrounds for menus and battles, spritesheets, and a button design. 
All buttons in the game use the same button img, just with different text on top.

## Design Considerations
There was no artistic direction for the project until I started working on the final artworks for the game. Since the game was an RPG, I thought a dungeon would be a nice fit, so the backgrounds and ui elements were designed to fit that theme.
Pixel art was used for the characters, since it was easier to animate.

## Areas of Improvement
There are a few bugs I've found that I just did not have the time to fix, like how the enemy's energy bar occasionally changes as a new enemy enters.
Character sprites were planned to change, but there was not enough time to create the final versions.
There was a vague idea of making a simple dialogue system to keep track of the battle, but it was not implemented in the end.
The overall balancing of the game may need work.
Sound was not added due to lack of time.