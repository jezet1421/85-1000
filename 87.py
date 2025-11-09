import re  

texto = input("Ingresa una cadena de texto: ")


patron = r'\d+\.\d+|\.\d+|\d+'

numeros_encontrados = re.findall(patron, texto)

numeros_float = [float(num) for num in numeros_encontrados]

print(numeros_float)
