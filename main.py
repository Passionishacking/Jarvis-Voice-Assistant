import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
from google import genai
from google.genai import types as genai_types
from gtts import gTTS
import pygame
import os

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "39ded2c678bf487993833e63a66b4eb4"

def speak_old(text):
    engine.say(text)
    engine.runAndWait()

def speak(text):
    tts = gTTS(text)
    tts.save("temp.mp3")

    # Initialize Pygame mixer
    pygame.mixer.init()
    # Load the MP3 files
    pygame.mixer.music.load('temp.mp3')
    # Play the MP3 file
    pygame.mixer.music.play()
    # Keep the program running until the music stops playing
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    pygame.mixer.music.unload()
    os.remove('temp.mp3')

def aiProcess(command):
    client = genai.Client(
        api_key="AIzaSyD136HqHxR4VbtnKvtGtt1y0EZm3DUY9ek",
    )
    response = client.models.generate_content(
        model= "gemini-2.5-flash",
        contents= (
            "Answer in one short, simple sentence, "
            "using only plain text letters, numbers, and spaces. "
            "Do not use bullet points, asterisks, emojis, or any symbols.",
            command
        ),
    )
    return response.text

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)
    elif "news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")
        if r.status_code == 200:
            # Parse the JSON Response
            data = r.json()
            # Extract the articles
            articles = data.get('articles',[])
            # Print the headlines
            for article in articles:
                speak(article['title'])

    else:
        #Let GenAI handle the request
        output = aiProcess(c)
        speak(output)


if __name__  == "__main__":
    speak("Initializing Jarvis....")
    while True:
        # Listen for the wake word "Jarvis"
        # Obtain audio from the microphone
        r = sr.Recognizer()
        
        # Recognize speech using Google
        print("recognizing...")
        try:
            with sr.Microphone() as source:
                r.adjust_for_ambient_noise(source, duration=1)
                print("Listening....")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
                wake_word = r.recognize_google(audio)
            if(wake_word.lower() == "jarvis"):
                speak("Jarvis Activated")
                # Listen for command
                with sr.Microphone() as source:
                    print("Jarvis Activated....")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processCommand(command)


        except Exception as e:
            print(f"Google error: {e}")
