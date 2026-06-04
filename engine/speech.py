import random
import eel
import pyttsx3

from engine.sound import loadup


def speak1(text):
    
   # print("Jarvis:", text)
    engine = pyttsx3.init()                 
    voices = engine.getProperty('voices')
    engine.setProperty('rate', 185)
    engine.setProperty('voice', voices[0].id)

    eel.DisplayMessage(text)
    engine.say(text)
    eel.receiverText(text)
    engine.runAndWait() 

def speak(text):
    eel.hideHood()
   # print("Jarvis:", text)
    engine = pyttsx3.init()                 
    voices = engine.getProperty('voices')
    engine.setProperty('rate', 185)
    engine.setProperty('voice', voices[0].id)

    eel.DisplayMessage(text)
    engine.say(text)
    eel.receiverText(text)
    engine.runAndWait()
    eel.ShowHood()                     

def loading_speak(text):
    loadup()                                
    speak(text)  


def random_speak(responce):
    choice = random.choice(responce)
    speak(choice)



 

