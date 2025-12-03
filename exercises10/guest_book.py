from pathlib import Path

name = ''
names = []

print("Enter all guests name, one at a time. Enter 'q' once you're finished")
while name != 'q':
    name = input("Enter a name: ")
    if name != 'q':
        names.append(name.title())

names_string = ''
for name in names:
    names_string += name + '\n'

path = Path('guest_book.txt')
path.write_text(names_string)