import re  

texto = input("Ingresa un texto con fechas (dd/mm/aaaa): ")


patron = r'\b(?:0[1-9]|[12][0-9]|3[01])/(?:0[1-9]|1[0-2])/[0-9]{4}\b'

fechas = re.findall(patron, texto)

print("Fechas encontradas:")
print(fechas)
