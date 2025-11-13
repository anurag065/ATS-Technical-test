SETUP SUMMARY:
Windows:
bash python -m venv venv
venv\Scripts\activate
pip install streamlit requests SpeechRecognition google-generativeai pyaudio
python -m streamlit run app.py

Mac:
bashbrew install portaudio
python3 -m venv venv
source venv/bin/activate
pip install streamlit requests SpeechRecognition google-generativeai pyaudio
python -m streamlit run app.py
```