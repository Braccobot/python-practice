favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
    }

people = ['mario', 'luigi', 'jen', 'sasuke', 'phil']

for person in people:
    if person in favorite_languages:
        print(f"Thanks for taking the poll, {person}")
    else:
        print(f"Please take the poll, {person}")