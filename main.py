import sys
import auth
import deck_service
import card_service
import review_service

current_user = None

def printMenu():
    print("\n" + "-"*30)
    print(f"Hello, {current_user["email"]}")
    print("-"*30)
    print("1- Create new deck: ")
    print("2- Add card to deck: ")
    print("3- List my decks: ")
    print("4- Study NOW! :")
    print("5- LogOut: ")
    print("-"*30)

def studySession():
    print("-"*30)
    print("Study session started!")
    print("-"*30)
    due_cards = review_service.get_due_cards(current_user["id"])
    if len(due_cards) == 0:
        print("Great job ! No cards to review today !")
        return
    print(f"You have {len(due_cards)} cards to review today.")

    for item in due_cards:
        card = item["card"]

        print(f"Question: {card['front']}")
        input("Press enter to see the answer..")
        print(f"Answer: {card['back']}")
        print("-"*30)

        while True:
            try:
                score = int(input("Rate your memory(0:forgot, 5:perfect): "))
                if 0 <= score <= 5:
                    review_service.process_review(card["id"],score)
                    break
                else:
                    print("Please enter a number between 0 and 5: ")
            except ValueError:
                print("Invalid input. Please enter a number. ")

    print("\n ---Session complete!---")


def main():
    global current_user
    print("\n")
    print("-"*30)
    print("Welcome to study buddy! ")
    print("-"*30)

    while True:
        if current_user is None:
            print("\n ---AUTH MENU---")
            print("1-LogIn")
            print("2-Register")
            print("3-Exit")

            choice = input("Choice: ")
            
            if choice == "1":
                email = input("Email: ")
                password = input("Password: ")
                user = auth.login_user(email,password)
                if user:
                    current_user = user
            
            elif choice == "2":
                email =input("Email: ")
                password = input("Password: ")
                user = auth.register_user(email,password)
            elif choice == "3":
                print("GoodBye!!")
                sys.exit()
            else:
                print("Invalid choice!!")
        
        else:
            printMenu()
            choice = input("Select an option: ")

            if choice == "1":
                name = input("Deck name: ")
                desc = input("Description: ")
                deck_service.create_deck(current_user["id"],name,desc)
            elif choice == "2":
                my_decks = deck_service.list_decks(current_user["id"])
                if not my_decks:
                    print("You have not decks. Create one first!")
                    continue
                print("\n ---Your decks---")

                for i in my_decks:
                    print(f"ID: {i['id']} | Name: {i['name']}")
                
                try:
                    deck_id =int(input("Enter deck ID to add cart to: "))
                    front = input("Front question: ")
                    back = input("Back answer")
                    card_service.add_card(deck_id,front,back)
                except ValueError:
                    print("Invalid ID! ")    
            elif choice == "3":
                my_decks = deck_service.list_decks(current_user["id"])
                print("\n---My decks---")
                for i in my_decks:
                    print(f" - {i['name']} ({i['description']})")
            elif choice == "4":
                studySession()
            elif choice =="5":
                print("Logging Out ...")
                current_user = None
            else:
                print("Invalid choice!")

if __name__ == "__main__":
    main()


