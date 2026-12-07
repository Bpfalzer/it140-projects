"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}


# TODO: Set the player's starting room for the simplified prototype.
currernt_room = "Great Hall"

print("Welcome to the Text Adventure Game!")
print("Enter 'go north', 'go south', 'go east', or 'go west' to move.")
print("Enter 'exit' to quit the game.")

#   5. Continue until the required exit condition is reached.
while current_room != "exit":
    # 1. Display the current room.
    print(f"\n You are in the {current_room}")
    # 2. Prompt for a movement command or "exit".
    command = input("Enter your command: ").strip().lower()
    if command == "exit":
        current_room = "exit"
    # 3. Branch for a valid move, exit, or invalid input.
    elif command.startswith("go "):
        direction = command[3:]
        #  4. Update the room only after a valid movement command. 
        if direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
        else:
            print("Invalid move. Try another direction.")
    else:
        print("Invalid command. Please try again.")

print("Thanks for playing!")


# TODO: Run and debug all milestone cases in prototype/README.md.
