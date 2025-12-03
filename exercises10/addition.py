first_number = input("First number: ")
second_number = input("Second number: ")

try:
    first_number = int(first_number)
    second_number = int(second_number)
except ValueError:
    print("Can't add something that isn't a number :/")
else:
    print(first_number + second_number)