import storage
import datetime
import math

def get_due_cards(user_id):
    srs_list = storage.load_json("srs_state.json")
    cards = storage.load_json("cards.json")

    today = datetime.date.today().isoformat()
    due_list = []

    for srs in srs_list:
        if srs["due_date"] <= today:

            found_card = None
            for card in cards:
                if card["id"] == srs["card_id"]:
                    found_card = card
                    break

            if found_card:
                
                combined_data = {
                    "card": found_card,
                    "srs": srs
                }
                due_list.append(combined_data)
    return due_list

def process_review(card_id,quality_score):
    
    srs_list = storage.load_json("srs_state.json")

    target_srs = None

    for srs in srs_list:
        if srs["card_id"] == card_id:
            target_srs = srs
            break
    if not target_srs:
        print("Error! srs record not found")
        return
    
    repetition = target_srs["repetition"]
    interval = target_srs["interval_days"]
    ef = target_srs["ef"]
    q = quality_score

    new_ef = ef + (0.1 - (5 - q) * (0.08 + (5 - q) * 0.02))

    if new_ef < 1.3:
        new_ef = 1.3

    if q < 3: 
        repetition = 0
        interval = 1 
    else:
        repetition +=1
        if repetition ==1:
            interval = 1
        elif repetition ==2:
            interval = 6 
        else:
            interval = math.ceil(interval * new_ef)
    
    today_date = datetime.date.today()
    new_due_date = today_date + datetime.timedelta(days=interval)

    target_srs["repetition"] = repetition
    target_srs["interval_days"] = interval
    target_srs["ef"] = round(new_ef,2)
    target_srs["due_date"] = new_due_date.isoformat()
    
    storage.save_json("srs_state.json",srs_list)
    
    print(f"Card reviewed! Next review in {interval} days.")

"""
----------- TESTING ------------
"""

if __name__ == "__main__":
    
    todo_list = get_due_cards(1)
    print(f"Cards due today: {len(todo_list)}")
    
    if len(todo_list) >0:
        first_item = todo_list[0]
        card_id = first_item["card"]["id"]
        print(f"Reviewing card: {first_item['card']['front']}")

        print("User gave score: 5(perfect)")
        process_review(card_id,5)

        new_todo = get_due_cards(1)
        print(f"Cards due after review: {len(new_todo)}")

        if len(new_todo) < len(todo_list):
            print("Success! Card was rescheduled for later.")
        else:
            print("Error! Card is still due today.")
    else:
        print("Warning ! No cards to test ! ")


