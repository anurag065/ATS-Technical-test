import streamlit as st
from datetime import datetime
from weather_service import WeatherService
from speech_service import SpeechService
from ai_service import GeminiAIService

st.set_page_config(
    page_title="Weather Voice Assistant", 
    page_icon="🌤️",
    layout="centered"
)

if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'weather_data' not in st.session_state:
    st.session_state.weather_data = None

GEMINI_API_KEY = "AIzaSyCOqvNFrrXoh6wTkEViY9vdpX6Fe-owQ6Q"
OPENWEATHER_API_KEY = "315001b456041db6ffb7b3a224d24c5a"  

weather_service = WeatherService(OPENWEATHER_API_KEY)
speech_service = SpeechService()
ai_service = GeminiAIService(GEMINI_API_KEY)

def main():
    st.title("🌤️ Weather Voice Assistant")
    st.markdown("**AI-powered weather assistant with Japanese voice input & smart suggestions**")
    
    st.markdown("---")
    
    st.subheader("🎤 Voice Input")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        if st.button("🎤 Speak in Japanese", use_container_width=True, type="primary"):
            with st.spinner("🎧 Listening for Japanese speech..."):
                voice_result = speech_service.recognize_japanese_speech()
                if voice_result and not voice_result.startswith("Timeout"):
                    st.session_state.voice_input = voice_result
                    st.success(f"Recognized: {voice_result}")
                else:
                    st.error(voice_result)
    
    with col2:
        text_input = st.text_input(
            "Or type your question:",
            value=st.session_state.get('voice_input', ''),
            placeholder="Example: What's the weather like today?"
        )
    
    city_input = st.text_input(
        "City Name:",
        value="Tokyo",
        placeholder="Tokyo, New York, London, Paris..."
    )
    
    if st.button("🔍 Get Weather & AI Suggestions", use_container_width=True, type="secondary"):
        if city_input:
            with st.spinner("Getting weather data..."):
                raw_weather = weather_service.get_weather(city_input)
                if raw_weather:
                    weather_data = weather_service.format_weather_data(raw_weather)
                    st.session_state.weather_data = weather_data
                    
                    user_query = text_input or st.session_state.get('voice_input', '')
                    ai_suggestion = ai_service.generate_weather_suggestions(weather_data, user_query)
                    
                    st.session_state.chat_history.append({
                        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "city": city_input,
                        "query": user_query,
                        "weather": weather_data,
                        "ai_response": ai_suggestion
                    })
                    
                    st.success("✅ Weather data and AI suggestions retrieved successfully!")
                else:
                    st.error("❌ Could not retrieve weather data. Please check the city name.")
    
    if st.session_state.weather_data:
        st.markdown("---")
        st.subheader("🌤️ Current Weather")
        
        weather = st.session_state.weather_data
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric(
                "Temperature", 
                f"{weather['temperature']}°C",
                f"Feels like {weather['feels_like']}°C"
            )
        
        with col2:
            st.metric("Humidity", f"{weather['humidity']}%")
        
        with col3:
            st.metric("Wind Speed", f"{weather['wind_speed']} m/s")
        
        st.info(f"🌤️ **{weather['city']}, {weather['country']}**: {weather['description']}")
    
    if st.session_state.chat_history:
        latest_chat = st.session_state.chat_history[-1]
        
        st.markdown("---")
        st.subheader("🤖 AI Suggestions")
        
        st.markdown(latest_chat['ai_response'])
    
    if len(st.session_state.chat_history) > 1:
        st.markdown("---")
        st.subheader("💬 Chat History")
        
        for i, chat in enumerate(reversed(st.session_state.chat_history[:-1])):
            with st.expander(f"🕐 {chat['timestamp']} - {chat['city']}"):
                if chat['query']:
                    st.write(f"**Question**: {chat['query']}")
                st.write(f"**Weather**: {chat['weather']['temperature']}°C, {chat['weather']['description']}")
                st.write(f"**AI Suggestion**: {chat['ai_response'][:100]}...")
    
    st.markdown("---")
    with st.expander("📖 How to Use"):
        st.markdown("""
        ### 🚀 Features:
        - 🎤 **Japanese Voice Input** - Click microphone and speak in Japanese
        - 🌤️ **Real-time Weather** - Get current weather for any city
        - 🤖 **AI Suggestions** - Smart recommendations powered by Gemini AI
        - 👕 **Fashion Advice** - What to wear based on weather
        - 🏃 **Activity Tips** - Indoor/outdoor activity suggestions
        
        ### 📱 How to Use:
        1. **🎤 Voice**: Click "Speak in Japanese" and say something in Japanese
        2. **📝 Text**: Or type your question in the text box
        3. **🏙️ City**: Enter the city you want weather for
        4. **🔍 Get Results**: Click "Get Weather & AI Suggestions"
        
        ### 🎌 Japanese Voice Examples:
        - "今日の天気は？" (What's today's weather?)
        - "何を着ればいい？" (What should I wear?)
        - "外出に適した天気？" (Is it good weather for going out?)
        - "傘は必要？" (Do I need an umbrella?)
        """)

if __name__ == "__main__":
    main()