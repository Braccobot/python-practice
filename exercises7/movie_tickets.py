prompt = "What's your age?\nType quit to exit the program\n"
while True:
    age = input(prompt)
    if age == 'quit':
        break
    age = int(age)
    if age < 3:
        cost = 0
    elif age < 12:
        cost = 10
    else:
        cost = 15
    print(f"The cost for one movie ticket is {cost}\n")