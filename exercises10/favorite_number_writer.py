from pathlib import Path
import json

path = Path('favorite_number.json')
while True:
    number = input("What's your favorite number? Enter an integer: ")
    try:
        number = int(number)
    except ValueError:
        print("Please enter an integer")
    else:
        path.write_text(json.dumps(number))
        print("I'll remember it :)")
        break