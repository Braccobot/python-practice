from only_user import User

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
