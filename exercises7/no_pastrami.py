sandwich_orders = ['tuna', 'pastrami', 'pastrami', 'regular', 'pastrami', 'knuckle']
finished_sanwdiches = []

print(sandwich_orders)

print("We ran out of pastrami :/")
while 'pastrami' in sandwich_orders:
    sandwich_orders.remove('pastrami')

while sandwich_orders:
    sandwich = sandwich_orders.pop()
    print(f"Made you a {sandwich} sandwich")
    finished_sanwdiches.append(sandwich)

print("List of sandwiches made:")
for sandwich in finished_sanwdiches:
    print(sandwich)