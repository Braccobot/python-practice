from random import choice

lottery = [0,1,2,3,4,5,6,7,8,9,'a','b','c','d','e']
winning_ticket = [choice(lottery) for i in range(0,4)]
print("Any ticket matching these 4 numbers/letters wins a prize:")
print(winning_ticket)