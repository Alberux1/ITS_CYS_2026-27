# uso il for per scorrere una lista di numeri

voti = [25, 28,30, 18, 22, 29]


totale = 0
for voto in voti:
    totale += voto


print("il totale dei voti è:", totale)
media = totale / len(voti)
print(f"la media dei voti è: {media:.2f}")
