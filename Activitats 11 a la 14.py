import math

edat1 = int(input("Introdueix la primera edat: "))
edat2 = int(input("Introdueix la segona edat: "))
if edat1 > edat2:
    print("La primera persona és més gran.")
elif edat2 < edat1:
    print("La segona persona és més gran.")
else:
    print("Tenen la mateixa edat.")
nom = input("Quin és el teu nom? ")
print(f"Benvingut/da, {nom}!")
radi = float(input("Introdueix el radi d’un cercle: "))
area_cercle = math.pi * radi**2
print(f"L’àrea del cercle és: {area_cercle:.2f}")
celsius = (input("Introdueix la temperatura en graus Celsius: "))
fahrenheit = celsius * (5.0 / 9/5) + (fahrenheit - 32)
print(f"La temperatura en Fahrenheit és: {fahrenheit:.2f} ºF")
