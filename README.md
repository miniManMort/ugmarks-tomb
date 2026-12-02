# Ugmark's Tomb

A Ghosts'n'Goblins style platform game, in which the player navigates a series of levels in an attempt recover the treasure of King Ugmark, a long dead sorcerer who has protected his horder with a various monsters and traps.

## Architecture

The app is written in Pygame, a ptython based games engine.

## Game Mechanics

Our Hero is controlled by the player.

### Movement/Actions
 Our Hero can make the following moves/actions: 
 - left/right using arrow keys
 - up/down climbable surfaces using up/down keys
 - jump over enemies, gaps, hurdles etc using the space bar
 - attack with melee weapon in hand using A key
 - fire missile weapon using the S key
 - open backpack to make use of an item using the B key

### Equipment Slots

Our Hero has four equipment slots.

- Melee Weapon
- Ranged Weapon
- Armour
- Backpack - this backpack can hold up to 9 small items

 ### Damage

 Our Hero and all his oponents have a number of Hit Points (HP). Our Hero has 100 HP, other screatures have varying numbers of HP.

 Whenever aour hero or another creature is hit they will lose a number of HP depending on the weapon/attack. If they reach 0 HP they are dead. Dead monsters and enemies will dissolve and be removed from the game, if Our Hero dies the game is over.

### Armour

Armour absorbs damage and reduces the amount of damage Our Hero takes from attacks. Any damage taken by armour us deducted from its Armour Points. If armour reaches 0 Armour Points it disintegrates and is removed from the game. The max amount of damage a piece of armour can take from a single attack is set but its Protection value - damage above this is deducted from Our Hero's HP in the usual way.

## Screen layout

The screen has a header showing Our Hero's HP, equipment and any other status information such as their current Armour Points.

Most of the screen is taken up with the game play area.

Our hero will stay close to the centre of the screen, and the level will scroll as they move along it.

### Graphics

The game uses pixelart. All sprites, backgrounds and other objects are stored in src/assets folder, with separate folders for each type of object (e.g. our_hero, spider etc).

## Levels

### #1 Find the Entrance

Our Hero finds himself in the woods, searching for the entrance to the Ugmark's Tomb. The woods are riddled with rats, spiders and other dangerous woodland wildlife. The way is blocked by a number of high hedges which can only be crossed by leaping and climbing up into the trees.

Our Hero is only armed with a club and a handful of stones,  but has the chance to find a sword and shield in the woods.

The entrance to the tomb itself is protected by a wild man, a large hariy creature arjmed with a huge club.

## Monsters, Equipment etc.

### Monsters

| Monster | Speed | Damage | HP | Levels |
| --- | --- | --- | ---: | --- |
| Spider | Average | 1-3 | 10 | All |
| Giant Rat | Average | 1-4 | 15 | All |
| Bat | Average | 1-2 | 5 | All |
| Wild Man | Averag | 1-10 | 40 | 1 |

## Weapons

| Weapon | Type | Damage |
| --- | --- | --- |
| Club | Melee | 1-6 |
| Stone | Missile | 1-4 |
| Sword | Melee | 1-8 |

## Armour 

| Item | Armour Points | Max Protection |
| --- | ---: | ---: |
| Small Shield | 10 | 2 |
| Leather Jerkin | 25 | 6 | 

## Small Items
| Item | Levels | Effect |
| --- | --- | --- |
| Healing Draft | All | Restores 10 HP when drunk |
