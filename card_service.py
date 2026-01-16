import storage
import datetime

def add_card(deck_id,front,back):
    cards = storage.load_json("cards.json")

    new_card_id = 1

    if len(cards) > 0:
        new_card_id = cards[-1]["id"] + 1 

    new_card = {
        "id": new_card_id,
        "deck_id": deck_id,
        "front": front,
        "back": back
    }
    cards.append(new_card)
    storage.save_json("cards.json",cards)

    srs_list = storage.load_json("srs_state.json")

    today = datetime.date.today().isoformat()

    new_srs = {
        "card_id": new_card_id,
        "repetition": 0,
        "interval_days": 0,
        "ef": 2.5,
        "due_date": today
    }

    srs_list.append(new_srs)
    storage.save_json("srs_state.json",srs_list)
    print(f"Card added: {front}")

def get_cards(deck_id):
    cards = storage.load_json("cards.json")
    result = []
    for card in cards:
        if card["deck_id"] == deck_id:
            result.append(card)
    return result


"""
--------- TESTING ---------
"""

if __name__ == "__main__":
    import deck_service

    my_deck = deck_service.create_deck(1,"english 101","basic words")

    add_card(my_deck["id"],"Apple","Elma")
    add_card(my_deck["id"],"Computer","Bilgisayar")


    cards = get_cards(my_deck["id"])
    print(f"Total cards : {len(cards)} ")
    print(f"First card : {cards[0]["front"]} --> {cards[0]["back"]}")


    srs_data = storage.load_json("srs_state.json")
    if len(srs_data) >= 2:
        print("Success! cards and srs records created properly")
    else:
        print("Error! srs records missing")