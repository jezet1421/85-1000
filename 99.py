import requests  

numero = input("Ingresa un número: ").strip()
url = f"https://numbersapi.com/{numero}?json"

respuesta = requests.get(url)

datos = respuesta.json()

print(f"Trivia sobre el número {numero}:")
print(datos["text"])
