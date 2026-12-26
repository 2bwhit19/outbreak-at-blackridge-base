# Outbreak at Blackridge Base

A text-adventure game written in Python by **Brian Whitney**, originally built for **IT 140 (Introduction to Scripting)** at Southern New Hampshire University.

You are trapped in a military base during a zombie outbreak. Six items are scattered across the base — a Weapon, Medical Supplies, a Flashlight, Food Rations, a Radio, and Key Cards. Collect all six before entering the Command Center, where the Infected Military Commander is waiting. Walk in without every item and you lose.

The catch: the Command Center is one move north of where you start. The whole game is resisting that shortcut and working your way around the base first.

## How to run

Requires Python 3. No external libraries.

```bash
python3 text_based_game.py
```

## How to play

| Command | What it does |
|---|---|
| `go north` / `go south` / `go east` / `go west` | Move to the connected room |
| `get <item name>` | Pick up the item in the current room, e.g. `get medical supplies` |
| `help` | Show the instructions again |
| `exit` | Quit the game |

Example start:

```text
You are in the Main Entrance
Inventory: []
-----------------------------------
Enter a command: go west

You are in the Armory
Inventory: []
You see a Weapon
-----------------------------------
Enter a command: get weapon
You picked up Weapon!
```

## Map

```text
                 [Command Center]----[Security Room]
                        |                    |
                        |             [Communications Room]
                        |                    |
[Main Entrance]    (villain)          [Supply Room]
       |                                     |
   [Armory]----[Medical Bay]----[Barracks]---+
```

Rooms and items:

- **Main Entrance** — start; north to the Command Center (villain), west to the Armory
- **Armory** — Weapon
- **Medical Bay** — Medical Supplies
- **Barracks** — Flashlight
- **Supply Room** — Food Rations
- **Communications Room** — Radio
- **Security Room** — Key Cards; west into the Command Center
- **Command Center** — Infected Military Commander; entering ends the game

## How it works

- The map is a **dictionary of dictionaries**: each room maps directions to neighboring rooms, with an optional `item` key for pickups. That one data structure drives movement, item placement, and the win check.
- The game loop reads a command, splits it into words, and dispatches on the first word (`go`, `get`, `help`, `exit`), with invalid commands and blocked directions handled instead of crashing.
- Picking up an item appends it to the inventory list and deletes it from the room, so it can't be collected twice.
- Entering the Command Center checks `len(inventory) == 6` to decide the win/lose ending.
- The room map is deep-copied at startup so a game never mutates the original data.

## What I learned

- Modeling a game world as nested dictionaries instead of hard-coding every move
- Input parsing and validation: multi-word item names, wrong directions, empty commands
- Planning with pseudocode and a room map before writing the code, then debugging movement room by room

## Notes

This is the cleaned-up version of my IT 140 final project: same map, items, and win/lose logic as the original submission, with formatting, comments, a `help`/`exit` command, and this README added afterward (with AI assistance for the cleanup and documentation). I can walk through how every part of the game works.
