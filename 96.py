import requests 

url = "https://pokeapi.co/api/v2/pokemon/25"
respuesta = requests.get(url)

datos = respuesta.json()

nombre = datos["name"]

tipos = [tipo["type"]["name"] for tipo in datos["types"]]

print(f"Nombre del Pokémon: {nombre.capitalize()}")
print("Tipos:", ", ".join(tipos))
