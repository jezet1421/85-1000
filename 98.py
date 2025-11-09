import requests  # 1. Importar la librería requests

# Pedir al usuario una palabra para buscar su definición
palabra = input("Ingresa una palabra en inglés: ").strip().lower()

# 2. Hacer la petición GET a la API de DictionaryAPI
url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{palabra}"
respuesta = requests.get(url)

# Verificar que la petición fue exitosa
if respuesta.status_code == 200:
    datos = respuesta.json() 
    definicion = datos[0]["meanings"][0]["definitions"][0]["definition"]

    print(f"Palabra: {palabra}")
    print(f"Definición principal: {definicion}")
else:
    print(f"No se encontró la palabra '{palabra}'. Código de estado: {respuesta.status_code}")
