sandwich_orders = ['tuna', 'regular', 'knuckle']
finished_sanwdiches = []

while sandwich_orders:
    sandwich = sandwich_orders.pop()
    print(f"Made you a {sandwich} sandwich")
    finished_sanwdiches.append(sandwich)

print("List of sandwiches made:")
for sandwich in finished_sanwdiches:
    print(sandwich)