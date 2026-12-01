# Operatori aritmetici
# somma: 5 + 2 = 7
# sottrazione: 5 - 2 = 3
# moltiplicazione: 5 * 2 = 10
# divisione: 5 / 2 = 2.5 (restituisce float)
# divisione intera: 5 // 2 = 2
# resto/modulo: 5 % 2 = 1
# ** potenza: 2** 3 = 8

import math

a = 30
b = 5
quadrato_di_a = a ** 2

print("Somma", a + b)
print("Sottrazione", a - b)
print("Moltiplicazione", a * b)
print("Divisione", a / b)
print("Divisione intera", a // b)
print("Resto", a % b)
print("Potenza", a ** b)
print("quadrato di a:", quadrato_di_a)

print("radice quadrata di a:", math.sqrt(a))

print(help(math))