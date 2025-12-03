from pathlib import Path

path = Path('exercises10/learning_python.txt')
contents = path.read_text()
print(f"{contents.replace('Python', 'C')}\n")

lines = contents.splitlines()
for line in lines:
    print(line.replace('Python', 'C'))