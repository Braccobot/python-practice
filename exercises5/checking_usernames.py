current_users = ['Mario', 'Luigi', 'Totti', 'S4SUK3', 'batman']
new_users = ['TOTTI', 'naruto', 'john', 'S4suk3', 'trump']

current_users_lower = []
for user in current_users:
    current_users_lower.append(user.lower())

for user in new_users:
    user_lower = user.lower()
    if user_lower in current_users_lower:
        print("The username has already been taken")
    else:
        print("The username is available")