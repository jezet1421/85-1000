import re  

contrasena = input("Ingresa una contraseña: ")

tiene_mayuscula = re.search(r'[A-Z]', contrasena)
tiene_minuscula = re.search(r'[a-z]', contrasena)
tiene_numero = re.search(r'\d', contrasena)
tiene_longitud = len(contrasena) >= 8

if tiene_mayuscula and tiene_minuscula and tiene_numero and tiene_longitud:
    print(" Contraseña segura")
else:
    print(" Contraseña insegura")
