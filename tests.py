import unittest
import os 
import shutil
import auth
import deck_service
import storage

class TestStudyBudyy(unittest.TestCase):
    def setUp(self):
        if os.path.exists("data"):
            shutil.rmtree("data")
        os.makedirs("data")
    

    def test_register_login(self):
        result = auth.register_user("example1@gmail.com","password123")
        self.assertTrue(result, "The registration failed!")

        user = auth.login_user("example1@gmail.com","wrong")
        self.assertIsNone(user,"Login made with the wrong password!")

        user = auth.login_user("example1@gmail.com","password123")
        self.assertIsNotNone(user,"Could not be logged in with the correct password!")
        self.assertEqual(user["email"],"example1@gmail.com")

    def test_deck_creation(self):
        auth.register_user("example2@gmail.com","pass")
        user = auth.login_user("example2@gmail.com","pass")

        deck = deck_service.create_deck(user["id"],"Test Deck","Desc")
        self.assertEqual(deck["name"],"Test Deck")
        decks = storage.load_json("decks.json")
        self.assertEqual(len(decks),1)


if __name__ == "__main__":
    unittest.main()


