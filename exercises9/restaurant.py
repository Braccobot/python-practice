class Restaurant:
    def __init__(self, name, type):
        self.name = name
        self.type = type
    def describe_restaurant(self):
        print(f"{self.name} is a {self.type}-type restaurant")
    def open_restaurant(self):
        print(f"{self.name} is now open")
