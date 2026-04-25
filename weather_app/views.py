from django.http import HttpResponse
from django.shortcuts import render
import requests

# Create your views here.
def home(request):
    return render(request,"homepage.html")


def weather(request):
    api_key = "1a80ddc4fc690649bbefde1b8c69b04f"

    weather_data = None
    default_weather = []

    default_cities = [
        "Dhaka",
        "London",
        "New York",
        "Tokyo",
        "Dubai",
        "Sydney"
    ]

    def get_weather(city):
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={api_key}"

        try:
            response = requests.get(url).json()

            if response.get("cod") == 200:
                return {
                    "city": response["name"],
                    "country": response["sys"]["country"],
                    "temperature": round(response["main"]["temp"]),
                    "feels_like": round(response["main"]["feels_like"]),
                    "description": response["weather"][0]["description"].title(),
                    "icon": response["weather"][0]["icon"],
                    "humidity": response["main"]["humidity"],
                    "wind": response["wind"]["speed"],
                    "pressure": response["main"]["pressure"],
                    "visibility": response.get("visibility", 0) / 1000,
                    "min_temp": round(response["main"]["temp_min"]),
                    "max_temp": round(response["main"]["temp_max"]),
                }
            else:
                return None

        except:
            return None

    if request.method == "POST":
        city = request.POST.get("city")

        searched_weather = get_weather(city)

        if searched_weather:
            weather_data = searched_weather
        else:
            weather_data = {
                "error": "City not found! Please enter a valid city name."
            }

    for city in default_cities:
        data = get_weather(city)
        if data:
            default_weather.append(data)

    return render(request, "weather.html", {
        "weather": weather_data,
        "default_weather": default_weather
    })