pizzas = ['margherita', 'quattro formaggi', 'diavola']
for pizza in pizzas:
    print(f"I love {pizza}\n")
print("I do not 'like' pizza, i LOVE it\n")

friend_pizzas = pizzas[:]

pizzas.append('capricciosa')
friend_pizzas.append('pizza ai funghi')

print("My favorite pizzas are:")
for pizza in pizzas:
    print(pizza)
print("My friend's favorite pizzas are:")
for pizza in friend_pizzas:
    print(pizza)