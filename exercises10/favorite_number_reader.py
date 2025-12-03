from pathlib import Path
import json

path = Path('favorite_number.json')
try:
    contents = path.read_text()
except FileNotFoundError:
    print(f"Couldn't find the {path} file")
else:
    number = json.loads(contents)
    print(f"I know your favorite number! It's {number}")