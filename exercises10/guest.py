from pathlib import Path

name = input("Enter your name: ")
name = name.title()

path = Path('guests.txt')
path.write_text(name)