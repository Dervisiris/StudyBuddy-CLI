import json
import os

# The folder where we will save our files (Verilerin kaydedileceği klasör)
DATA_FOLDER = "data"

def load_json(filename):
    """
    Reads data from a JSON file and returns a list.
    (JSON dosyasından veriyi okur ve liste olarak döndürür.)
    """
    # Create file path: data/filename (Dosya yolunu oluştur)
    file_path = os.path.join(DATA_FOLDER, filename)

    # If file doesn't exist, return empty list (Dosya yoksa boş liste dön)
    if not os.path.exists(file_path):
        return []

    # Open and read file (Dosyayı aç ve oku)
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)

def save_json(filename, data):
    """
    Saves the list to a JSON file.
    (Listeyi JSON dosyasına kaydeder.)
    """
    # Check if folder exists, if not create it (Klasör yoksa oluştur)
    if not os.path.exists(DATA_FOLDER):
        os.makedirs(DATA_FOLDER)

    # Create file path (Dosya yolunu oluştur)
    file_path = os.path.join(DATA_FOLDER, filename)

    # Write data to file (Veriyi dosyaya yaz)
    with open(file_path, "w", encoding="utf-8") as f:
        # indent=4 makes it readable (Okunabilir olması için girinti bırak)
        json.dump(data, f, indent=4, ensure_ascii=False)

# --- TEST CODE (Only runs when you run this file directly) ---
if __name__ == "__main__":
    print("--- TEST 1: STARTING ---")
    
    # 1. Prepare dummy data (Deneme verisi hazırla)
    test_data = [
        {"name": "Ali", "score": 90},
        {"name": "Ayse", "score": 95}
    ]
    
    # 2. Try to save (Kaydetmeyi dene)
    print("Saving data to test.json...")
    save_json("test.json", test_data)
    
    # 3. Try to load (Okumayı dene)
    print("Loading data from test.json...")
    loaded_data = load_json("test.json")
    
    # 4. Check if they are equal (Eşit mi diye bak)
    if test_data == loaded_data:
        print("✅ SUCCESS! storage.py is working correctly.")
    else:
        print("❌ ERROR! Saved and loaded data do not match.")