from random import randint

class Die:
    def __init__(self, sides=6):
        self.sides = sides
    
    def roll_die(self):
        print(f"The {self.sides}-sided die has rolled a {randint(1, self.sides)}")

six_die = Die()
for i in range(0,10):
    six_die.roll_die()

ten_die = Die(10)
twenty_die = Die(20)

for i in range(0,10):
    ten_die.roll_die()
    twenty_die.roll_die()