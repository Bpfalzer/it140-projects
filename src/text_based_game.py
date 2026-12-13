"""Project Two starter for the student's text-based adventure game."""

# Bryce Pfalzer


def show_instructions():
    print("You enter into Thalrik the Soulless castle and the first room that you find your self in is the Entrance hall.\n"
    "You can type go north, go south, go east and go west to navigate your way through the castle. Be aware that \n"
    "there are 8 rooms in total including the room that you are currently in and the boss room where Thalrik the Soulless \n"   
    "resides. To defeat Thalrik you'll need to collect the 6 magtical items that are spread thoughout the castle. You can collect the \n"
    "items by typing get followed by the items name. If you attempt to slay him without collecting all 6 magical items you will surely die. \n"
    "So make haste, collect the magical items, slay Thalrik the Souless and rid Dawnreach from this cursed darkness!")

def show_status(current_room, inventory, rooms):
    print(f"You are currently in the {current_room}")
    print(f"Your current inventory is as follows: \n{inventory}")
    if 'item' in rooms[current_room] and rooms[current_room]['item'] not in inventory:
        print(f"Would you like to pick up {rooms[current_room]['item']}?")
    else:
        print(f"There is no new item in the {current_room}.")
    
    print("Choose a direction to go.")

def move_player(current_room, direction, rooms):
    if direction in rooms[current_room]:
        current_room = rooms[current_room][direction]
    else:
        print("invalid move. Try another direction.")
    
    return current_room

def get_item(item, current_room, inventory, rooms):
    if item in inventory:
        print(f"You have already collected {item}.")
    else:
        if 'item' in rooms[current_room] and rooms[current_room]['item'] == item:            
            inventory.append(item)
            print(f"you have collected {rooms[current_room]['item']}.")
            print(inventory)
        else:
            print("item is not available in this room")
    return inventory
        



    


def main():

    """Run the main gameplay loop."""
rooms = {
    'Entrance Hall': {
        'north': 'Barracks'}
        , 
        'Barracks': {
            'item': 'Dawnreach Armour',
            'north': 'Library',
            'west': "Blacksmith's Workshop",
            'east': 'Alchemy Laboratory',
            'south': 'Entrance Hall'}
        ,
        'Alchemy Laboratory': {
            'item': 'Healing Potion',
            'north': 'Treasury',
            'west': 'Barracks'}
        ,
        'Treasury': {
            'item': 'Enchanted Amulet',
            'west': 'Library',
            'south': 'Alchemy Laboratory'}
        ,
        'Library': {
            'item': 'Spell Book',
            'north': 'Throne Room',
            'west': 'Armory',
            'east': 'Treasury',
            'south': 'Barracks',}
        ,
        'Armory': {
            'item': 'Embersteel Sword',
            'east': 'Library',
            'south': "Blacksmith's Workshop"}
        ,
        "Blacksmith's Workshop": {
            'item': 'Sunforged Shield',
            'north': 'Armory',
            'east': 'Barracks'}
        ,
        'Throne Room': {
            'Boss': 'Thalrik the Soulless',
            'south': 'Library'}}

current_room = "Entrance Hall"

inventory = []

show_instructions()

game_over = False


while game_over == False:
    show_status(current_room, inventory, rooms)

    command = input("Enter your command: ")
    if command.startswith("go "):
        direction = command[3:]
        current_room = move_player(current_room, direction, rooms) 
    elif command.startswith("get "):
        item = command[4:]
        get_item(item, current_room, inventory, rooms)
    else:
        print("Please reenter a command")
    if current_room == "Throne Room":
        if len(inventory) < 6:
            print("You have died to Thalrik the Soulless, dooming the Kingdom of Dawnreach to an eternal night :(.")
            game_over = True
        elif len(inventory) == 6:
            print("Congradulations! You have defeated Thalrik the Soulless, sending him back to whatever hole that he crawled out of. \n"
            "And the eternal night curse has been lifted! :D")
            game_over = True

if __name__ == "__main__":
    main()
