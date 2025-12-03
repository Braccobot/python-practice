from pathlib import Path
import json

def get_stored_number(path):
    if path.exists():
        contents = path.read_text()
        number = json.loads(contents)
        return number
    else:
        return None
    
def store_new_number(path):
    number = input("What's your favorite number? ")
    contents = json.dumps(number)
    path.write_text(contents)
    print("I'll remember it ;)")

def remember_number():
    path = Path('favorite_number.json')
    number = get_stored_number(path)
    if number:
        print(f"Your favorite number is {number}")
    else:
        store_new_number(path)

remember_number()