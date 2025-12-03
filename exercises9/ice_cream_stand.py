class Restaurant:
    def __init__(self, name, type):
        self.name = name
        self.type = type

    def describe_restaurant(self):
        print(f"{self.name} is a {self.type}-type restaurant")

    def open_restaurant(self):
        print(f"{self.name} is now open")

class IceCreamStand(Restaurant):
    def __init__(self, name, type):
        super().__init__(name, type)
        self.flavors = ['vanilla', 'chocolate']
    
    def get_flavors(self):
        print("Here are the available flavors for an ice cream:")
        for flavor in self.flavors:
            print(f"\t-{flavor}")

stand = IceCreamStand('Ligmacream', 'Ice Cream Stand')
stand.describe_restaurant()
stand.get_flavors()