print("Jednoduchá kalkulačka")
a = float(input("Zadej první číslo: "))
b = float(input("Zadej druhé číslo: "))
operace = input("Zadej operaci (+, -, *, /): ")

if operace == "+":
    print("Výsledek:", a + b)
elif operace == "-":
    print("Výsledek:", a - b)
elif operace == "*":
    print("Výsledek:", a * b)
elif operace == "/":
    if b != 0:
        print("Výsledek:", a / b)
    else:
        print("Nelze dělit nulou!")
else:
    print("Neznámá operace.")
