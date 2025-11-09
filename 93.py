import requests  

url = "https://numbersapi.com/42?json"
respuesta = requests.get(url)

datos = respuesta.json()

print("Trivia del número 42:")
print(datos["text"])
