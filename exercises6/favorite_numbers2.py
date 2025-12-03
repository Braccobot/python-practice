favorite_numbers ={
    'mario' : [1],
    'luigi' : [2,3],
    'totti' : [10],
    'sasuke' : [69, 420],
    'elon musk' : [10]
}

for person, numbers in favorite_numbers.items():
    print(f"\n{person.title()}'s favorite numbers are:")
    for number in numbers:
        print(f"\t{number}")