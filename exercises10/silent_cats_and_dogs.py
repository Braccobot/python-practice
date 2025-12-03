from pathlib import Path

def print_contents(path):
    try:
        contents = path.read_text()
    except FileNotFoundError:
        pass
    else:
        words = contents.split()
        for word in words:
            print(word)

filenames = ['dogs.txt', 'cats.txt']
for filename in filenames:
    path = Path(filename)
    print_contents(path)
