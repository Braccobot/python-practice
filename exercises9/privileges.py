class User:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name
        self.full_name = f"{first_name} {last_name}"

    def describe_user(self):
        print(f"The user's full name is {self.full_name}")

    def greet_user(self):
        print(f"Hello {self.full_name}")

class Privileges:
    def __init__(self, privileges=['can add post', 'can delete post',
                                    'can ban users', 'can ligma sugma tugma']):
        self.privileges = privileges

    def show_privileges(self):
        print("Here's a list of privileges granted to an admin:")
        for privilege in self.privileges:
            print(f"\t-{privilege}")
        

class Admin(User):
    def __init__(self, first_name, last_name):
        super().__init__(first_name, last_name)
        self.privileges = Privileges(['can ugabuga'])
