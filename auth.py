import storage
import hashlib
import os

def hash_password(password,salt=None):
    if salt is None:
        salt = os.urandom(16).hex()

    hash_obj = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode('utf-8'),
        bytes.fromhex(salt),
        100000
    )
    return hash_obj.hex(),salt

def register_user(email,password):
    users = storage.load_json("users.json")

    for user in users:
        if user["email"] == email:
            print("Error! Email is already exists.")
            return False
        
    new_id = 1 
    if len(users) > 0:
        new_id = users[-1]["id"] + 1 

    hashed_password, salt = hash_password(password)

    new_user = {
        "id": new_id,
        "email": email,
        "password_hash": hashed_password,
        "salt": salt
    }
    users.append(new_user)
    storage.save_json("users.json",users)
    print(f"Registration successful!, user id : {new_id}")

    return True

def login_user(email,password):
    users = storage.load_json("users.json")

    for user in users:
        if user["email"] == email:
            stored_salt = user["salt"]

            input_hash , _ = hash_password(password,stored_salt)

            if input_hash == user["password_hash"]:
                print("Login successful!")
                return user
            else:
                print("Error, login is not successful!")
                return None
    
    print("Error, user not found! ")
    return None

"""
---------- TESTING ----------
"""

if __name__ == "__main__":

    register_user("student1@gmail.com","password123")
    
    login_user("student1@gmail.com","password321") # wrong password

    login_user("student1@gmail.com","password123") # correct password




    
