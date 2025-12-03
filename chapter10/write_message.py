from pathlib import Path

contents = "I love programming!! :DDD\n"
contents += "I love creating new games!!! :DDDDD\n"
contents += "I also love working with data!!!! :DDDDDDDD\n"

path = Path('chapter10/programming.txt')
path.write_text(contents)