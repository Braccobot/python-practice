usernames = ['admin', 'mario', 'luigi', 'totti', 'xXSasuke420Xx']

for username in usernames:
    if username == 'admin':
        print("Hello admin, would you like to see a report?")
    else:
        print(f"Hello {username.title()}")