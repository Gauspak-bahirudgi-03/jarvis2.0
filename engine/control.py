import os
import time
import webbrowser

from engine.speech import *



def open_website(site):
    raw_name = site
    site = site.lower().replace("website", "").strip()
    if not site.startswith("http"):
        if "." not in site:  
            site = f"https://www.{site}.com"  # e.g. youtube -> youtube.com
        else:
            site = f"https://{site}"
    speak_name = raw_name.split(".")[0].title() 
    loading_speak(f"Ok Sir, {speak_name} Website is opening")
    webbrowser.open(site)
    time.sleep(2)
    speak(f"Sir The {speak_name} website has been opened in your web")


def open_youtube_liked():
    loading_speak("Sure Sir, youtube liked videos are display soon")
    url = "https://www.youtube.com/playlist?list=LL"
    webbrowser.open(url)
    speak("Sir Youtube liked videos are opened")

def open_youtube_history():
    url = "https://www.youtube.com/feed/history"
    webbrowser.open(url)
    speak("Sir Youtube History opened")

def open_chrome_history():
    loading_speak("Ok Sir, Chrome history opening")
    url = "chrome://history/"
    webbrowser.open(url)
    speak("sir Google chrome history opened")

def open_google_history():
    loading_speak("Done Sir, google history is going to open")
    url = "https://myactivity.google.com/myactivity"
    webbrowser.open(url)
    speak("Sir Google history opened")

def open_youtube():
    global youtube_opened
    loading_speak("Sure Sir, The Youtube is Opening") 
    webbrowser.open("https://youtube.com")
    youtube_opened = True
    speak("Sir Youtube has been opened")
    time.sleep(5)

    
def open_chrome():
    global chrome_opened
    try:
        loading_speak("Opening Google Chrome")
        os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")
    except FileNotFoundError:
        loading_speak("Opening Google Chrome") 
        os.system("chrome.exe")  # fallback if PATH is set
    speak("Sir Google chrome has been opened")

