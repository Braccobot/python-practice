prompt = "Please enter the name of the topping you wish to add to your pizza"
prompt += "\nEnter quit to exit the program\nTopping: "
topping = ''
while topping != 'quit':
    topping = input(prompt)
    if topping != 'quit':
        print(f"I will add {topping.title()} to the pizza\n")