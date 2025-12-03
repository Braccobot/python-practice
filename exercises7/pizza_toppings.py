prompt = "Please enter the name of the topping you wish to add to your pizza"
prompt += "\nEnter quit to exit the program\nTopping: "
while True:
    topping = input(prompt)
    if topping == 'quit':
        break
    print(f"I will add {topping.title()} to the pizza\n")