from pathlib import Path
import json

def get_stored_user(path):
    if path.exists():
        contents = path.read_text()
        user = json.loads(contents)
        return user
    else:
        return None
    
def greet_new_user(path):
    user = {}
    user['name'] = input("What is your name? ")
    user['age'] = input("What's your age? ")
    user['job'] = input("What's your job? ")
    contents = json.dumps(user)
    path.write_text(contents)
    print(f"We'll remember you when you come back, {user['name']}!")

def greet_user():
    path = Path('username.json')
    user = get_stored_user(path)
    if user:
        answer = input(f"Is this you? ---> {user['name']}\n"
                       "Enter 'y' for yes, or anything else for no: ")
        if answer == 'y':
            print(f"Welcome back, {user['name']}!\nHere's the info currently stored about you:")
            for key, value in user.items():
                print(f"\t{key}: {value}")
        else:
            greet_new_user(path)
    else:
        greet_new_user(path)

greet_user()