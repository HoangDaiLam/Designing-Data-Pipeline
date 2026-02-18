from game_character import GameCharacter

def simulate_battle(characters: list[GameCharacter]):
    print("\n--- Battle Simulation ---")
    for c in characters:
        print(c.attack())
        print(c.defend())
    print("--- Battle End ---\n")
