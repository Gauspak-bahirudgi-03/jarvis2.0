import os
import sys

import eel
from playsound import playsound  # this imports the function directly

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

@eel.expose
def startingSound():
    music_start = resource_path("www\\assests\\audio\\starting.mp3")
    playsound(music_start)  # ✅ just call it directly

@eel.expose
def hotsound():
    music_hot = resource_path("www\\assests\\audio\\click.mp3")
    playsound(music_hot)  # ✅ fixed

@eel.expose
def clicksound():
    music_hot = resource_path("www\\assests\\audio\\click1.mp3")
    playsound(music_hot)

@eel.expose
def loadup():
    music_load = resource_path("www\\assests\\audio\\Access.mp3")
    playsound(music_load)
    
def typingSound():
    music_load = resource_path("www\\assests\\audio\\typing.mp3")
    playsound(music_load)

def errorSound():
    music_load = resource_path("www\\assests\\audio\\Alert.mp3")
    playsound(music_load)
    
@eel.expose
def jarvisSound():
    music_load = resource_path("www\\assests\\audio\\Futuristic.mp3")
    playsound(music_load)   # ✅ fixed





@eel.expose
def playAssistantSound():
    music_directry = resource_path("www\\assests\\audio\\intro.mp3")
    playsound(music_directry)


