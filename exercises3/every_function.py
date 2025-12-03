list = ["boh", "buh", "tuh", "fuh"]
print(list)

list.append("muh")
print(list)

list.insert(0, "nuh")
print(list)

del list[0]
print(list)

removed = list.pop(2)
print(list)
print(removed)

list.remove("muh")
print(list)

print(sorted(list))
print(list)

list.reverse()
print(list)

list.sort()
print(list)

list.sort(reverse=True)
print(list)

print(len(list))
