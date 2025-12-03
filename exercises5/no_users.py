usernames = []

if usernames:
    for username in usernames:
        if username == 'admin':
            print("Hello admin, would you like to see a report?")
        else:
            print(f"Hello {username.title()}")
else:
    print("We need to find some users!")