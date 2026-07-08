import requests

city=input("Enter city name: ")
url=f"https://wttr.in/{city}?format=j1"

try:
    data=requests.get(url,timeout=10).json()
    current=data["current_condition"][0]
    print("\nWeather Report")
    print("-"*30)
    print("City:",city.title())
    print("Temperature:",current["temp_C"],"°C")
    print("Humidity:",current["humidity"],"%")
    print("Weather:",current["weatherDesc"][0]["value"])
    print("Wind Speed:",current["windspeedKmph"],"km/h")
except Exception as e:
    print("Unable to fetch weather.")
    print(e)
