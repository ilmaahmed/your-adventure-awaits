# main.py
# Handles all user interaction, display, and the main game loop.
# Imports logic and story data from story.py.
# Written for Group 1 (Ilma, Jeremy, Long) - CIS 3260

import story   # <-- pulls in all scene data and logic functions
import scores  # <-- saves and loads the high score


# ==========================================
# DISPLAY FUNCTIONS
# ==========================================

def Scene_display(scene_data):
    """Prints the description of the current scene and its numbered options."""
    print("\n" + "=" * 55)
    print(scene_data["text"])
    options = scene_data["options"]
    if options:
        print("\nWhat do you want to do?")
        for i, option in enumerate(options, start=1):
            print(f"  {i}. {option}")


def Display_inventory(inventory):
    """Prints the player's current inventory items."""
    print("\n--- Inventory " + "-" * 40)
    if not inventory:
        print("  (empty)")
    else:
        for item in inventory:
            print(f"  + {item}")
    print("-" * 54)


def Display_stats(health, inventory):
    """Prints health bar and inventory in a compact block."""
    filled = int((health / 100) * 20)
    bar = "█" * filled + "░" * (20 - filled)
    print(f"\nHealth: [{bar}] {health}/100")
    Display_inventory(inventory)


def Show_score(player_name, ending_scene, health, inventory):
    """Prints the final score and saves it if it's a new high score."""
    score = story.Calculate_score(ending_scene, health, inventory)
    print(f"\nFinal score: {score}")
    if scores.Save_if_high_score(player_name, score):
        print("*** New high score! ***")
    else:
        best = scores.Load_high_score()
        print(f"High score: {best['score']} by {best['name']}")


# ==========================================
# INPUT FUNCTIONS
# ==========================================

def Retrieve_player_name():
    """Prompts the player for their name and returns it."""
    name = ""
    while not name.strip():
        name = input("Enter your name, adventurer: ").strip()
        if not name:
            print("  Please enter a name to continue.")
    return name


def Retrieve_player_choice(number_choices):
    """
    Prompts the player for a numbered choice and validates the input.
    Keeps prompting until a valid integer in [1, number_choices] is entered.
    """
    while True:
        user_input = input(f"Enter your choice (1-{number_choices}): ").strip()
        if user_input.isdigit():
            choice = int(user_input)
            if 1 <= choice <= number_choices:
                return choice
            else:
                print(f"  Please pick a number between 1 and {number_choices}.")
        else:
            print("  Invalid input — please enter a number.")


# ==========================================
# MAIN GAME LOOP
# ==========================================

def Play_game(player_name):
    """Runs one full playthrough from the start scene to an ending."""
    print("\n" + "*" * 55)
    print(story.Retrieve_intro(player_name))
    print("*" * 55)

    inventory     = []
    health        = 100
    current_scene = "start"
    just_arrived  = True   # False when re-showing a scene after a blocked choice

    while True:
        # 1-4. Enter the scene: damage/healing, lose check, pick up items
        if just_arrived:
            current_scene, scene_data, health, inventory = story.Enter_scene(
                current_scene, health, inventory
            )
        if scene_data is None:
            print(f"\n[ERROR] Scene '{current_scene}' not found. Ending game.")
            break

        # 5. Display stats and scene
        Display_stats(health, inventory)
        Scene_display(scene_data)

        # 6. Check for ending
        if story.Is_ending(current_scene):
            print("\n" + story.Retrieve_ending_message(current_scene))
            Show_score(player_name, current_scene, health, inventory)
            break

        # 7. Get player choice
        num_options = len(scene_data["options"])
        choice = Retrieve_player_choice(num_options)
        choice_index = choice - 1  # zero-based for list access

        # 8. Check item requirements for this choice
        allowed, message = story.Check_item_requirement(
            current_scene, choice_index, inventory
        )
        if not allowed:
            print(message)
            print("  Choose a different option.")
            just_arrived = False   # re-display without re-applying damage/items
            continue

        # 9. Advance to the next scene
        current_scene = scene_data["next_scenes"][choice_index]
        just_arrived  = True


# ==========================================
# ENTRY POINT (also called from game.py)
# ==========================================

def Main():
    """Entry point — asks for player name once, then loops for play-again."""
    print("\n" + "=" * 55)
    print("         YOUR ADVENTURE AWAITS")
    print("=" * 55)

    player_name = Retrieve_player_name()

    best = scores.Load_high_score()
    if best:
        print(f"Current high score: {best['score']} by {best['name']}")

    print(f"\nYour Adventure Awaits, {player_name}.")
    print("=" * 55)

    play_again = "y"
    while play_again.lower() in ("y", "yes"):
        Play_game(player_name)
        play_again = input("\nWould you like to play again? (y/n): ").strip()

    print(f"\nThanks for playing, {player_name}. Safe travels!")


if __name__ == "__main__":
    Main()
