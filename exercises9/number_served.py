class Restaurant:
    def __init__(self, name, type):
        self.name = name
        self.type = type
        self.number_served = 0

    def describe_restaurant(self):
        print(f"{self.name} is a {self.type}-type restaurant")

    def open_restaurant(self):
        print(f"{self.name} is now open")

    def set_number_served(self, served):
        self.number_served = served

    def increment_number_served(self, served):
        self.number_served += served

bruttone = Restaurant('Bruttone', 'Cazzaro')
print(f"{bruttone.number_served}")
bruttone.number_served = 3
print(f"{bruttone.number_served}")
bruttone.set_number_served(5)
print(f"{bruttone.number_served}")
bruttone.increment_number_served(10)
print(f"{bruttone.number_served}")