guests = ["Sun Tzu", "Da Vinci", "Gerry Scotti", "Totti"]
print(f"ao {guests[0]} magnamose quarcosa")
print(f"ao {guests[1]} magnamose quarcosa")
print(f"ao {guests[2]} magnamose quarcosa")
print(f"ao {guests[3]} magnamose quarcosa")

print("no vabbe, ce sta un tavolo piu grosso")

guests.insert(0, "Marracash")
guests.insert(3, "Elon Musk")
guests.append("Gandhi")

print(f"ao {guests[0]} magnamose quarcosa")
print(f"ao {guests[1]} magnamose quarcosa")
print(f"ao {guests[2]} magnamose quarcosa")
print(f"ao {guests[3]} magnamose quarcosa")
print(f"ao {guests[4]} magnamose quarcosa")
print(f"ao {guests[5]} magnamose quarcosa")
print(f"ao {guests[6]} magnamose quarcosa")

print("come non detto, ce sta posto solo pe tre")

removed_guest = guests.pop()
print(f"scusa {removed_guest}, non ce sta posto")
removed_guest = guests.pop()
print(f"scusa {removed_guest}, non ce sta posto")
removed_guest = guests.pop()
print(f"scusa {removed_guest}, non ce sta posto")
removed_guest = guests.pop()
print(f"scusa {removed_guest}, non ce sta posto")
removed_guest = guests.pop()
print(f"scusa {removed_guest}, non ce sta posto")

print(f"ao {guests[0]}, tu poi ancora veni")
print(f"ao {guests[1]}, tu poi ancora veni")

del guests[0]
del guests[0]

print(guests)