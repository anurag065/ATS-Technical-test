import requests

class WeatherService:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "http://api.openweathermap.org/data/2.5/weather"
    
    def get_weather(self, city):
        """Get current weather for a city"""
        if not self.api_key:
            return None
            
        params = {
            "q": city,
            "appid": self.api_key,
            "units": "metric",
            "lang": "ja"
        }
        
        try:
            response = requests.get(self.base_url, params=params)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Weather API error: {e}")
            return None
    
    def format_weather_data(self, weather_data):
        """Format weather data for display"""
        if not weather_data:
            return None
            
        return {
            "city": weather_data["name"],
            "country": weather_data["sys"]["country"],
            "temperature": weather_data["main"]["temp"],
            "feels_like": weather_data["main"]["feels_like"],
            "description": weather_data["weather"][0]["description"],
            "humidity": weather_data["main"]["humidity"],
            "wind_speed": weather_data["wind"]["speed"],
            "pressure": weather_data["main"]["pressure"]
        }