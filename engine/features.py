import datetime
import os
import random
import subprocess
import time
import webbrowser

import urllib

from plyer import notification
import pyautogui

from engine.command import takecommand
from engine.speech import loading_speak, speak




def notify_and_speak(title, message):
    # Show system notification
    notification.notify(
        title=title,
        message=message,
        timeout=5  # seconds
    )
    # Speak the message
    loading_speak(f"{title}. {message}")
# Global flags
youtube_opened = False
chrome_opened = False




# ---------------- YouTube Control ----------------


def yt_play_pause():
    global youtube_opened
    if not youtube_opened:
        speak("YouTube is not open. First open YouTube then play the video, May i open the youtube?")
        ans1 = takecommand().lower()
        if "yes" in ans1 or "yes open youtube" in ans1 or "yes open jarvis" in ans1: 
            open_youtube()
        else:
            speak("ok sir, Youtube will not opening")
    else:
        pyautogui.press("k")

def forward_10sec():
    global youtube_opened
    if not youtube_opened:
        speak("YouTube is not opened. First open YouTube then play the video, May i open the youtube")
        ans1 = takecommand().lower()
        if "yes" in ans1 or "yes open youtube" in ans1 or "yes open jarvis" in ans1:
             open_youtube()
        else:
            speak("ok sir, Youtube will not opening")
    else:
        pyautogui.press("l")

def backward_10sec():
    global youtube_opened
    if not youtube_opened:
        speak("YouTube is not opened. First open YouTube then play the video, then this will work for that, May i open the youtube?")
        ans2 = takecommand().lower()
        if "yes" in ans2 or "yes open youtube" in ans2 or "yes open jarvis" in ans2:
             open_youtube()
        else:
            speak("ok sir, Youtube will not opening")
    else:
        pyautogui.press("j")

def yt_nextvideo():
    global youtube_opened
    if not youtube_opened:
        speak("YouTube is not opened. First open YouTube then play the video, then it will play the next video, May i open the youtube?")
        ans1 = takecommand().lower()
        if "yes" in ans1 or "yes open youtube" in ans1 or "yes open jarvis" in ans1:
             open_youtube()
        else:
            speak("ok sir, Youtube will not opening")
    else:
        loading_speak("Playing next video")
        pyautogui.hotkey("shift", "n")


def yt_previousvideo():
    global youtube_opened
    if not youtube_opened:
        speak("YouTube is not opened. First open YouTube then play the video, then the command will execute, May i open the youtube for you")
        ans1 = takecommand().lower()
        if "yes" in ans1 or "yes open youtube" in ans1 or "yes open jarvis" in ans1:
             open_youtube()
        else:
            speak("ok sir, Youtube will not opening")
    else:
        loading_speak("Playing previous video")
        pyautogui.hotkey("shift", "p")

def yt_fullscreen():
    global youtube_opened
    if not youtube_opened:
        speak("YouTube is not open. First open YouTube then play the video")
        ans1 = takecommand().lower()
        if "yes" in ans1 or "yes open youtube" in ans1 or "yes open jarvis" in ans1:
             open_youtube()
        else:
            speak("ok sir, Youtube will not opening")
    else:
        speak("fullscreen mode")
        pyautogui.press("f")

# ---------------- Chrome Control ----------------

    
    chrome_opened = True
    time.sleep(5)

def chrome_newwindowgo():
    global chrome_opened
    if not chrome_opened:
        speak("sorry sir, Chrome is not opened, may I open the google chrome")
        ans = takecommand().lower()
        if "yes" in ans or "yes open google chrome" in ans or "yes open chrome" in ans:
            open_chrome()
        else:
            speak("Ok sir, Google chrome is not open")     
    else:
        loading_speak("Opening new  chrome window")
        pyautogui.hotkey("ctrl", "n")
        

def chrome_newtabgo():
    global chrome_opened
    if not chrome_opened:
        speak("sorry sir, Chrome is not opened, may I open the google chrome")
        ans = takecommand().lower()
        if "yes" in ans or "yes open google chrome" in ans or "yes open chrome" in ans:
            open_chrome()
        else:
            speak("Ok sir, Google chrome is not open") 
    else:
        loading_speak("new tab opened, going to new tab ")
        pyautogui.hotkey("ctrl", "t")
        

def chrome_nexttabopenedgo():
    global chrome_opened
    if not chrome_opened:
        speak("sorry sir, Chrome is not opened, may I open the google chrome")
        ans = takecommand().lower()
        if "yes" in ans or "yes open google chrome" in ans or "yes open chrome" in ans:
            open_chrome()
        else:
            speak("Ok sir, Google chrome is not open") 
    else:
        pyautogui.hotkey("ctrl", "tab")





def search_youtube(query: str):
    search_query = urllib.parse.quote_plus(query)  # Encode query for URL
    url = f"https://www.youtube.com/results?search_query={search_query}"
    webbrowser.open(url)
    print(f"Searched YouTube for: {query}")
