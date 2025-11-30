import speech_recognition as sr
import pyttsx3
from googletrans import Translator

def speak(text, language = "en"):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    voices = engine.getProperty('voices')

    if language == "en":
        engine.setProperty('voice', voices[0].id) 
    else:
        engine.setProperty('voice', voices[1].id)                                                                                                                                
    engine.say(text)
    engine.runAndWait()

def speech_to_text(source_language="en-US"):
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print(f"Please speak now in {source_language}...")
        try:
            audio = recognizer.listen(source, timeout=5)
            print("Recognizing speech...")                                                                                                                                 
            text = recognizer.recognize_google(audio, language=source_language)
            print(f"You said : {text}")                                                                                                                        
            return text
        except sr.UnknownValueError:
            print("Could not understand the audio. Please try again.")
            return speech_to_text(source_language)
        except sr.RequestError as e:
            print(f"API Error: {e}") 
        return ""

def translate_text(text, target_language = "es"):
    translator = Translator()
    translation = translator.translate(text, dest=target_language)
    print(f"Translated text: {translation.text}")                                                                                                                          
    return translation.text                                                                                                                                                

def display_language_options():
    print("Available languages:")
    print("1. English (en)")
    print("2. Hindi (hi)")      
    print("3. Tamil (ta)")
    print("4. Telugu (te)")
    print("5. Bengali (bn)")
    print("6. Marathi (mr)")
    print("7. Gujarati (gu)")
    print("8. Malayalam (ml)")
    print("9. Punjabi (pa)")

    source_choice = input("Select source language number (1-9): ")
    target_choice = input("Select target language number (1-9): ")

    language_dict = {
        "1": "en",
        "2": "hi",
        "3": "ta",
        "4": "te",
        "5": "bn",
        "6": "mr",
        "7": "gu",
        "8": "ml",
        "9": "pa"
    }

    source_language = language_dict.get(source_choice, "en")
    target_language = language_dict.get(target_choice, "hi")
    return source_language, target_language

def main():
    source_language, target_language = display_language_options()
    source_lang_code = source_language + "-IN" if source_language != "en" else "en-US"
    original_text = speech_to_text(source_language=source_lang_code)
    if original_text:
        translated_text = translate_text(original_text, target_language=target_language)
        speak(translated_text, language=target_language)
        print("Translation spoken out!")

        save_choice = input("Do you want to save the translation? (yes/no): ").lower()
        if save_choice == "yes":
            with open("translation.txt", "a", encoding="utf-8") as file:
                file.write(f"Original ({source_language}): {original_text}\n")
                file.write(f"Translated ({target_language}): {translated_text}\n\n")
            print("Translation saved to file.")

if __name__ == "__main__":
    main()
