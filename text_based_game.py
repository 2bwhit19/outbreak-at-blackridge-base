"""Outbreak at Blackridge Base.

A text-adventure game by Brian Whitney, originally built for IT 140
(Introduction to Scripting) at Southern New Hampshire University.

Collect all 6 items scattered around the base before entering the
Command Center, where the Infected Military Commander is waiting.
Enter the Command Center without every item and you lose.

Commands:
    go north / go south / go east / go west   Move between rooms
    get <item name>                           Pick up the item in a room
    help                                      Show the instructions again
    exit                                      Quit the game
"""

import copy

# The villain's room and how many items the player must collect to win.
VILLAIN_ROOM = "Command Center"
ITEMS_TO_WIN = 6

# Room connections and items for Outbreak at Blackridge Base.
# Each room maps a direction to the room it leads to; rooms with an
# "item" key hold something the player can pick up. The Command Center
# is reachable from the Main Entrance (north) and the Security Room
# (west), so the player has to resist taking the shortcut.
ROOMS = {
    "Main Entrance": {
        "north": "Command Center",
        "west": "Armory",
    },
    "Armory": {
        "east": "Main Entrance",
        "north": "Medical Bay",
        "item": "Weapon",
    },
    "Medical Bay": {
        "south": "Armory",
        "north": "Barracks",
        "item": "Medical Supplies",
    },
    "Barracks": {
        "south": "Medical Bay",
        "east": "Supply Room",
        "item": "Flashlight",
    },
    "Supply Room": {
        "west": "Barracks",
        "east": "Communications Room",
        "item": "Food Rations",
    },
    "Communications Room": {
        "west": "Supply Room",
        "south": "Security Room",
        "item": "Radio",
    },
    "Security Room": {
        "north": "Communications Room",
        "west": "Command Center",
        "item": "Key Cards",
    },
    "Command Center": {
        "south": "Main Entrance",
        "east": "Security Room",
        "item": "Infected Military Commander",
    },
}


def show_instructions():
    """Print the game title, goal, and available commands."""
    print("Outbreak at Blackridge Base")
    print("Collect all 6 items before facing the Infected Military Commander.")
    print("Move commands: go north, go south, go east, go west")
    print("Collect items: get item name")
    print("Other commands: help, exit")
    print("-----------------------------------")


def show_status(current_room, inventory, rooms):
    """Print the player's current room, inventory, and any visible item."""
    print(f"\nYou are in the {current_room}")
    print(f"Inventory: {inventory}")

    if "item" in rooms[current_room]:
        print(f"You see a {rooms[current_room]['item']}")

    print("-----------------------------------")


def main():
    """Run the game loop until the player wins, loses, or exits."""
    # Deep-copy the rooms so picking up items does not mutate the
    # module-level map (keeps the game replayable in one process).
    rooms = copy.deepcopy(ROOMS)
    current_room = "Main Entrance"
    inventory = []

    show_instructions()

    while True:
        show_status(current_room, inventory, rooms)

        try:
            command = input("Enter a command: ").lower().split()
        except EOFError:
            print("\nThanks for playing!")
            break

        if not command:
            print("Invalid command.")

        elif command[0] == "exit":
            print("Thanks for playing!")
            break

        elif command[0] == "help":
            show_instructions()

        elif len(command) == 2 and command[0] == "go":
            direction = command[1]

            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]

                # Entering the villain's room ends the game: win only
                # if every item has been collected first.
                if current_room == VILLAIN_ROOM:
                    if len(inventory) == ITEMS_TO_WIN:
                        print("\nCongratulations!")
                        print("You collected all 6 items and defeated the "
                              "Infected Military Commander!")
                        print("You survived the outbreak at Blackridge Base!")
                    else:
                        print("\nGAME OVER!")
                        print("The Infected Military Commander has defeated you!")
                        print("You did not collect all 6 items.")

                    print("Thanks for playing!")
                    break

            else:
                print("You cannot go that way.")

        elif command[0] == "get":
            item_name = " ".join(command[1:])

            if ("item" in rooms[current_room]
                    and item_name == rooms[current_room]["item"].lower()
                    and current_room != VILLAIN_ROOM):
                inventory.append(rooms[current_room]["item"])
                print(f"You picked up {rooms[current_room]['item']}!")
                del rooms[current_room]["item"]
            else:
                print("You cannot get that item.")

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
