import speech_recognition as sr
import pyttsx3
from googletrans import Translator

def speak(text,language="en"):
    engine=pyttsx3.init()
    engine.setProperty('rate',150)
    #voice
    voices=engine.getProperty('voices')
    if language=="en":
        engine.setProperty('voice',voices[0].id)
    else:
        engine.setProperty('voice',voices[1].id)
    engine.say(text)
    engine.runAndWait()
def speech_to_text():
    recognizer=sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening............")
        audio=recognizer.listen(source)
        try:
            print("Recognizing..............")
            text=recognizer.recognize_google(audio,language='en-US')
            print(f"User said: {text}")
            return text
        except sr.UnknownValueError:
            print("I did not understand that")
        except sr.RequestError as e:
            print(f"Could not request results; {e}")
    return ""
def translate_text(text,target_language):
    translator=Translator()
    transalation=translator.translate(text,dest=target_language)
    print(f"Translated Text: {transalation.text}")
    return transalation.text
#language options
def language_options():
    print("Available languages:")
    print("1. French (fr)")
    print("2. Spanish (es)")
    print("3. German (de)")
    print("4. Italian (it)")
    print("5. Chinese (zh-cn)")
    choice=input("Choose target language (enter code): ")
    return choice
def main():
    speak("Hello! I am your translator. Please speak something in English.")
    text=speech_to_text()
    if text:
        target_language=language_options()
        translated_text=translate_text(text,target_language)
        speak(translated_text,target_language)
        speak("Translation complete. Goodbye!")
if __name__=="__main__":
    main()