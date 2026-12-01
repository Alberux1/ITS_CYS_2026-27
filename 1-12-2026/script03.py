# scorrere una lista di numeri con il for

frutti = ["mela", "banana", "ciliegia", "arancia", "kiwi", "fragola"]


for frutto in frutti:
    print(frutto)

print("------------")


frutti.insert(2, "pera")

frutti.remove("kiwi")

for frutto in frutti:
    print(frutto)