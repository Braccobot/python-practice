while True:
    print("Enter two numbers. Enter 'q' to exit")
    first_number = input("First number: ")
    if first_number == 'q':
        break
    second_number = input("Second number: ")
    if second_number == 'q':
        break

    try:
        first_number = int(first_number)
        second_number = int(second_number)
    except ValueError:
        print("Can't add something that isn't a number :/\n")
    else:
        print(f"{first_number + second_number}\n")