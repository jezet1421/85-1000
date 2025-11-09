import re  

parrafo = input("Ingresa un párrafo: ")

oraciones = re.split(r'[.!?]', parrafo)

print("Oraciones encontradas:")
for oracion in oraciones:
    oracion_limpia = oracion.strip()
    if oracion_limpia: 
        print(oracion_limpia)
