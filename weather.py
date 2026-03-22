import requests
from plyer import notification

def get_location():
    try:
        response = requests.get("https://ipinfo.io/json")
        response.raise_for_status()
        data = response.json()
        loc = data['loc'].split(',')
        city = data.get('city', 'Unknown')
        return loc[0], loc[1], city
    except Exception as e:
        print(f"Error fetching location: {e}")
        return None, None, None

def get_weather(lat, lon, api_key):
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}&units=metric"
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        if data.get('cod') != 200:
            print(f"Weather API Error: {data.get('message')}")
            return None, None, None

        temp = data['main']['temp']
        weather_desc = data['weather'][0]['description']
        rain_chance = data.get('rain', {}).get('1h', 0)
        return temp, weather_desc, rain_chance
    except Exception as e:
        print(f"Error fetching weather: {e}")
        return None, None, None

API_KEY = "0fcb718fbcb1d9bfa5e22d26f3fdde8d"

lat, lon, city = get_location()

if lat and lon:
    temp, desc, rain = get_weather(lat, lon, API_KEY)
    if temp is not None:
        message = f"📍 Location: {city}\n🌡️ Temp: {temp}°C\n☁️ Weather: {desc}\n🌧️ Rain (last hour): {rain}mm"
    else:
        message = "Failed to fetch weather data."
else:
    message = "Unable to detect location."

notification.notify(
    title="Live Weather Update",
    message=message,
    timeout=10
)


