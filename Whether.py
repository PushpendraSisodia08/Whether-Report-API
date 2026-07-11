import os
import requests as req
from dotenv import load_dotenv

load_dotenv()

print("  𝄂𝄂𝄀𝄁  Welcome to the Weather Report App!  𝄂𝄂𝄀𝄁")
print("  𝄂𝄂𝄀𝄁  Get the latest weather information for your city!  𝄂𝄂𝄀𝄁")
print()
cityname = input("Enter the city name: ")
APIkey = os.getenv("OPENWEATHER_API_KEY")
url = f"https://api.openweathermap.org/data/2.5/weather?q={cityname}&appid={APIkey}&units=metric"

response = req.get(url)
if response.status_code == 200:
    data = response.json()

    print("\nAvailable data:")
    print("1) temperature")
    print("2) feels like")
    print("3) humidity")
    print("4) pressure")
    print("5) wind speed")
    print("6) description")

    choice = input("\nEnter the data you want (comma separated): ")

    selected = [item.strip().lower() for item in choice.split(",")]

    for item in selected:
        if item == "temperature":
            print(f"Temperature in {cityname} is : {data['main']['temp']}°C")

        elif item == "feels like":
            print(f"Feels Like in {cityname} is : {data['main']['feels_like']}°C")

        elif item == "humidity":
            print(f"Humidity in {cityname} is : {data['main']['humidity']}%")

        elif item == "pressure":
            print(f"Pressure in {cityname} is : {data['main']['pressure']} hPa")

        elif item == "wind speed":
            print(f"Wind Speed in {cityname} is : {data['wind']['speed']} m/s")

        elif item == "description":
            print(f"Weather in {cityname} is: {data['weather'][0]['description']}")

        else:
            print(f"{item} is not a valid option.")

else:
    print("Error fetching weather data.")