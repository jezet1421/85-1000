import re 

correo = input("Ingresa un correo electrónico: ")

patron = r'^[a-zA-Z]+@[a-zA-Z]+\.[a-zA-Z]+$'

if re.match(patron, correo):
    print("✅ El correo electrónico es válido.")
else:
    print(" El correo electrónico NO es válido.")
