import re  

palabras_prohibidas = ["tonto", "feo", "idiota", "burro"]

texto = input("Ingresa un texto: ")

patron = r'\b(' + '|'.join(palabras_prohibidas) + r')\b'

texto_censurado = re.sub(patron, lambda m: '*' * len(m.group()), texto, flags=re.IGNORECASE)

print("Texto censurado:")
print(texto_censurado)
