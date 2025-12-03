class User:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name
        self.full_name = f"{first_name} {last_name}"
    def describe_user(self):
        print(f"The user's full name is {self.full_name}")
    def greet_user(self):
        print(f"Hello {self.full_name}")

mario = User("Mario", "Mario")
luigi = User("Luigi", "Mario")

mario.describe_user()
mario.greet_user()
luigi.describe_user()
luigi.greet_user()