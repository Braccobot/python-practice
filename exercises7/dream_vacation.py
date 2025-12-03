vacations = {}

while True:
    user = input("What's your name? ")
    vacation = input("Tell me about your dream vacation: ")
    vacations[user] = vacation
    exit_status = input("Would you like for someone else to take the poll? (yes/no): ")
    if exit_status == 'no':
        break

print("Here are the results of the poll")
for user, vacation in vacations.items():
    print(f"{user.title()}: {vacation}")