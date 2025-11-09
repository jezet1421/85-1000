import re  

texto = input("Ingresa un texto que contenga correos electrónicos: ")

patron = r'([a-zA-Z0-9._%+-]+)@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

usuarios = re.findall(patron, texto)

print("Nombres de usuario encontrados:")
print(usuarios)
