preu = input("Introdueix el preu del producte (sense IVA): ")
preu_amb_iva = preu * 1.21
print(f"El preu amb IVA és: {preu_amb_iva:.2f} €")
distancia = (input("Introdueix la distància en quilòmetres: "))
temps = (input("Introdueix el temps en hores: "))
velocitat = distancia / temps
print(f"La velocitat mitjana és: {velocitat:.2f} km/h")
