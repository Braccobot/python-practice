class Restaurant:
    def __init__(self, name, type):
        self.name = name
        self.type = type
    def describe_restaurant(self):
        print(f"{self.name} is a {self.type}-type restaurant")
    def open_restaurant(self):
        print(f"{self.name} is now open")

er_bruttone = Restaurant('Er Bruttone', 'Cazzaro')
ching_chong = Restaurant('Ching Chong', 'Chinese')
ligma = Restaurant('Ligma', 'Sugondese')

er_bruttone.describe_restaurant()
ching_chong.describe_restaurant()
ligma.describe_restaurant()