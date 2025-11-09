import requests
import json  

url = "https://numbersapi.com/42?json"
respuesta = requests.get(url)

datos = respuesta.json()

with open("respuesta.json", "w", encoding="utf-8") as archivo:
    json.dump(datos, archivo, ensure_ascii=False, indent=4)

print(" Respuesta guardada en 'respuesta.json'")
