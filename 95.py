import requests 

url = "https://api.open-meteo.com/v1/forecast?latitude=19.43&longitude=-99.13&current_weather=true"

respuesta = requests.get(url)

datos = respuesta.json()

temperatura = datos["current_weather"]["temperature"]
viento = datos["current_weather"]["windspeed"]

print(f"Temperatura actual: {temperatura}°C")
print(f"Velocidad del viento: {viento} km/h")
