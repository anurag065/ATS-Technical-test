import speech_recognition as sr

class SpeechService:
    def __init__(self):
        self.recognizer = sr.Recognizer()
    
    def recognize_japanese_speech(self):
        """Recognize Japanese speech using Google Speech Recognition (FREE)"""
        try:
            with sr.Microphone() as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
            
            text = self.recognizer.recognize_google(audio, language='ja-JP')
            return text
            
        except sr.WaitTimeoutError:
            return "Timeout: No speech detected"
        except sr.UnknownValueError:
            return "Could not understand the speech"
        except sr.RequestError as e:
            return f"Speech recognition error: {e}"
        except Exception as e:
            return f"Error: {e}"