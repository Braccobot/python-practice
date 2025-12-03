class User:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name
        self.full_name = f"{first_name} {last_name}"
        self.login_attempts = 0

    def describe_user(self):
        print(f"The user's full name is {self.full_name}")

    def greet_user(self):
        print(f"Hello {self.full_name}")

    def increment_login_attempts(self):
        self.login_attempts += 1

    def reset_login_attempts(self):
        self.login_attempts = 0

mario = User("Mario", "Mario")
mario.increment_login_attempts()
mario.increment_login_attempts()
mario.increment_login_attempts()
mario.increment_login_attempts()
print(f"{mario.login_attempts}")
mario.reset_login_attempts()
print(f"{mario.login_attempts}")