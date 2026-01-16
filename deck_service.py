import storage 

def create_deck(user_id,name,description=""):
    decks = storage.load_json("decks.json")

    new_id = 1 
    if len(decks) > 0:
        new_id = decks[-1]["id"] + 1 
    
    new_deck = {
        "id": new_id,
        "user_id": user_id,
        "name": name,
        "description": description
    }
    decks.append(new_deck)
    storage.save_json("decks.json",decks)
    print(f"Deck created: {name}")
    return new_deck

def list_decks(user_id):
    decks = storage.load_json("decks.json")
    user_decks = []

    for deck in decks:
        if deck["user_id"] == user_id:
            user_decks.append(deck)
    return user_decks

def delete_deck(user_id,deck_id):
    decks = storage.load_json("decks.json")
    updated_decks = []

    for deck in decks:
        if deck["id"] == deck_id and deck["user_id"] == user_id:
            continue
        updated_decks.append(deck)
    
    storage.save_json("decks.json",updated_decks)
    print(f"Deck deleted ID : {deck_id}")