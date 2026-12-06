import requests
import json

url = "https://wttr.in/Dhaka?format=j1"

response = requests.get(url)
data = response.json()

weather = data["current_condition"][0]

city = data["nearest_area"][0]["areaName"][0]["value"]
temperature = weather["temp_C"]
description = weather["weatherDesc"][0]["value"]
humidity = weather["humidity"]
wind_speed = weather["windspeedKmph"]

print("Weather Information")
print("City:", city)
print("Temperature:", temperature + "°C")
print("Weather:", description)
print("Humidity:", humidity + "%")
print("Wind Speed:", wind_speed, "km/h")
