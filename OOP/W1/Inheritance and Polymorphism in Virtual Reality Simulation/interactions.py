from entity import Entity

def interact_with_all(entities: list[Entity]):
    print("\n--- Interactions ---")
    for e in entities:
        print(e.interact())
    print("--- End ---\n")
