prompt = "Please enter the name of the topping you wish to add to your pizza"
prompt += "\nEnter quit to exit the program\nTopping: "
active = True
while active:
    topping = input(prompt)
    if topping == 'quit':
        active = False
    else:
        print(f"I will add {topping.title()} to the pizza\n")