number = 15
string = 'Pizza'

print("Is the number equal to 15? True")
print(number == 15)

print("Is the number not equal to 15? False")
print(number != 15)

print("Is the number not equal to 16? True")
print(number != 16)

print("Is the number greater than 15? False")
print(number > 15)

print("Is the number greater than, or equal to, 15? True")
print(number >= 15)

print("Is the number less than 15? False")
print(number < 15)

print("Is the number less than, or equal to, 15? True")
print(number <= 15)

print("Is the number odd? True")
print((number % 2) == 1)

print("Is the number even? False")
print(((number % 2) == 0))

print("Is the number in the range (1,10)? False")
print(number in range(1,10))

print("Is the number in the range (10,20)? True")
print(number in range(10,20))

print("Is the number not in range (10,14)? True")
print(number not in range(10,14))

print("Is the number either in range (1,10) or (10,20)? True")
print(number in range(1,10) or number in range(10,20))

print("Is number in range (1,10) AND (10,20)? False")
print(number in range(1,10) and number in range(10,20))

print("Is the value of the string 'Pizza'? True")
print(string == 'Pizza')

print("Is the value of the string 'pizza'? False")
print(string == 'pizza')

print("Is the value of the string lowercased 'pizza'? True")
print(string.lower() == 'pizza')