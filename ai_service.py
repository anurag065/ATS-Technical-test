import google.generativeai as genai

class GeminiAIService:
    def __init__(self, api_key):
        self.api_key = api_key
        if api_key:
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel('gemini-2.5-flash')  
    
    def generate_weather_suggestions(self, weather_data, user_query=""):
        """Generate AI suggestions using Gemini"""
        if not self.api_key or not weather_data:
            return "AI service is not available"
        
        prompt = f"""
        Based on the weather information, provide practical suggestions in English:
        
        City: {weather_data['city']}
        Temperature: {weather_data['temperature']}°C (Feels like: {weather_data['feels_like']}°C)
        Weather: {weather_data['description']}
        Humidity: {weather_data['humidity']}%
        Wind Speed: {weather_data['wind_speed']} m/s
        
        User Query: {user_query}
        
        Please provide specific and practical suggestions for:
        1. **Fashion & Clothing Recommendations** - What to wear for this weather
        2. **Activity Suggestions** - Best indoor/outdoor activities for today
        3. **Health & Wellness Tips** - Any weather-related health advice
        4. **General Weather Tips** - Other helpful weather-related advice
        
        Respond in a friendly, conversational tone in English. Be practical and specific.
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"AI generation error: {str(e)}"
