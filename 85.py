import re 

texto = input("Ingresa una cadena de texto: ")

palabras_mayus = re.findall(r'\b[A-Z][a-zA-ZáéíóúÁÉÍÓÚñÑ]*', texto)

print("Palabras que comienzan con mayúscula:")
print(palabras_mayus)
