
# music
import datetime
from multiprocessing import process
import os
import random

import subprocess
import time

import psutil
import pyautogui
from engine.speech import *
import sys


def resource_path(relative_path):
    if hasattr(sys,"_MEIPASS"):
        return os.path.join(sys._MEIPASS,relative_path)
    return os.path.join(os.path.abspath("."),relative_path)

def fix_porcupine_dll_path():
    if hasattr(sys,"MEIPASS"):
        dll_path = os.path.join(
            sys._MEIPASS,
            "pvporcupine",
            "lib",
            "windows", 
            "amd64"
        )
        os.environ["PATH"] += os.pathsep + dll_path
        print("Porcupine dll path added:", dll_path)

def current_time():
     now = datetime.datetime.now().strftime("%I %M %p")
     speak(f"Sir The time is {now}, do you want any more help?")

def current_date():
     today = datetime.datetime.now().strftime("%d %B %Y")
     speak(f"Sir The date is {today}, do you want any more help?")

def current_day():
    today = datetime.datetime.now().strftime("%A")
    speak(f"Sir today is {today}, do you want any more help?")


MUSIC_FOLDER = r"C:\\Users\\SHREE\\Music"

# Play a specific song in Groove Music
def play_song_in_groove(song_path):
    if os.path.isfile(song_path):
        os.startfile(song_path)  # opens in Groove (if Groove is default)
    else:
        speak("Sir The song does not exist.")

# Play a random song from the folder
def play_random_music():
    songs = [f for f in os.listdir(MUSIC_FOLDER) if f.endswith((".mp3", ".wav"))]
    if not songs:
        speak("Sorry sir there is no music.")
        return

    song = random.choice(songs)
    song_path = os.path.join(MUSIC_FOLDER, song)
    speak(f"sir the song is playing now: {song}")
    play_song_in_groove(song_path)

# Stop music by closing Groove Music
def stop_music():
    try:
        import psutil
        for proc in psutil.process_iter(['name']):
            if proc.info['name'] == "Music.UI.exe":  # Groove Music process
                proc.terminate()
        speak("Ok sir, music stoped.")
    except Exception as e:
        speak("Sir, Unable to stop music: " + str(e))




def open_my_folder(path):
    try:
        loading_speak("Sure Sir, Opening your folder")
        os.startfile(path)
        speak("Sir your folder is opened")
        
    except Exception as e:
        speak("Sir file not found, I think you need find it in directory")





def windows_setting():
    loading_speak("Ok sir, opening settings")
    pyautogui.hotkey("win", "i")
    speak("Sir settings opened")


def open_specific_folder(query):
    query = query.lower()

    folders = {
        ("music folder","open music folder"): "C:\\Users\\SHREE\\Music",
        ("download folder","open download folder"): "C:\\Users\\SHREE\\Downloads",
        ("desktop folder", "open desktop folder"): "C:\\Users\\SHREE\\Desktop",
        ("my project folder", "open desktop folder"): "E:\\01 GAUSPAK\\Projects",
        ("jarvis folder", "open desktop folder"): "C:\\Users\\SHREE\\Desktop\\New folder (2)\\fully updated 1",
        ("document folder", "open document folder"): "C:\\Users\\SHREE\\Documents",
        ("screenshot folder", "open screenshot folder"): "C:\\Users\\SHREE\\Pictures\\Screenshots",
        ("videos folder", "open videos folder"): "C:\\Users\\SHREE\\Videos",
        ("local disk c", "open local disk c"): "C:\\",
        ("local disk e", "open local disk e"): "E:\\",
        ("local disk f", "open local disk f"): "F:\\"
    }

    for keys, path in folders.items():
        for phrase in keys:
            if phrase in query:
                loading_speak(f"Ok sir, Opening {phrase}")
                os.startfile(path)
                speak(f"Sir {phrase} is opened.")  # replace with loading_speak()
                return
    speak("This folder is not in my command, You have to go yourself to this folder")


# for apps opening 

def open_software(query):
    query = query.lower()

    # Remove trigger words
    query = query.replace("open", "").replace("software", "").strip()

    if query:   # if user actually said a software name
        try:
            loading_speak(f"Ok sir, Opening {query} software")
            pyautogui.press("winleft")      # open Start menu
            time.sleep(0.4)
            pyautogui.typewrite(query, interval=0.02)  # type software name
            time.sleep(0.3)
            pyautogui.press("enter")
            speak(f"Sir {query} is  opened")
        except Exception as e:
            loading_speak("Could not open application: " + str(e))
    else:
        speak("Please tell me which software you want to open.")



def empty_recycle_bin():
    confirm = input("Are you sure you want to empty the Recycle Bin? (yes/no): ").lower()
    if confirm == "yes":
        os.system('PowerShell.exe -NoProfile -Command "Clear-RecycleBin -Confirm:$false"')
        loading_speak("Recycle Bin has been emptied.")
    else:
        speak("Cancelled.")


# ---------------- Sound ----------------



def volume_up():
    for _ in range(5):
        pyautogui.press("volumeup")

def volume_down():
    for _ in range(5):
        pyautogui.press("volumedown")

def mute_volume():
    pyautogui.press("volumemute")

def unmute_volume():
    pyautogui.press("volumeunmute")


# ---------------- System Control ----------------
def shutdown():
    os.system("shutdown /s /t 1")

def restart():
    loading_speak("Ok Sir...!")
    speak("system is restarting")
    os.system("shutdown /r /t 1")

def sys_lock():
    loading_speak("Sure...")
    os.system("rundll32.exe user32.dll, LockWorkStation")
    speak("system locked")

def close_current_window():
     pyautogui.hotkey("alt","f4")
     loading_speak("closing sir")

def screenshot():
    loading_speak("Sure Sir, Taking screenshot")
    pyautogui.hotkey("win", "prtsc")
    speak("Sir, The screenshot has been saved at screenshot folder")

def paste():
    speak("Copy pasted sir")
    pyautogui.hotkey("ctrl", "v")

def copy():
    speak("Copied sir")
    pyautogui.hotkey("ctrl", "c")


# ---------------- Wi-Fi ----------------
def wifi_on():
    os.system("netsh interface set interface Wi-Fi enabled")
    speak("Sir, WiFi is enabled")

def wifi_off():
    os.system("netsh interface set interface Wi-Fi disabled")
    speak("sir, WiFi is disabled")

# ---------------- Bluetooth ----------------
def bluetooth_on():
    os.system("powershell -Command \"(Get-Service bthserv).Start()\"")
    speak("Ok Sir, Bluetooth enabled")

def bluetooth_off():
    os.system("powershell -Command \"(Get-Service bthserv).Stop()\"")
    speak("Sir, The Bluetooth turned off")

#------------- shortcut keys------------------/ 
def press_enter():
    speak("entered")
    pyautogui.press("enter")

def move_left():
    speak("left")
    pyautogui.press("left")

def move_down():
    speak("down")
    pyautogui.press("down")

def move_right():
    speak("right")
    pyautogui.press("right")

def move_up():
    speak("up")
    pyautogui.press("up")

def move_home():
    speak("home")
    pyautogui.press("home")

def move_end():
    speak("end")
    pyautogui.press("end")

def page_up():
    speak("page up")
    pyautogui.press("pageup")
def page_down():
    speak("page down")
    pyautogui.press("pagedown")


def select_all():
    speak("all selected")
    pyautogui.hotkey("ctrl", "a")

def select_left():
    speak("selecting from to end")
    pyautogui.keyDown("shift")
    pyautogui.press("left")
    pyautogui.keyUp("shift")

def select_right():
    speak("selecting")
    pyautogui.keyDown("shift")
    pyautogui.press("right")
    pyautogui.keyUp("shift")

def select_up():
    speak("selecting")
    pyautogui.keyDown("shift")
    pyautogui.press("up")
    pyautogui.keyUp("shift")

def select_down():
    speak("selecting")
    pyautogui.keyDown("shift")
    pyautogui.press("down")
    pyautogui.keyUp("shift")

def select_to_top():
    speak("selected ")
    pyautogui.keyDown("shift")
    pyautogui.keyDown("ctrl")
    pyautogui.press("down")
    pyautogui.keyUp("ctrl")
    pyautogui.keyUp("shift")

def select_to_end():
    speak("selected")
    pyautogui.keyDown("shift")
    pyautogui.keyDown("ctrl")
    pyautogui.press("end")
    pyautogui.keyUp("ctrl")
    pyautogui.keyUp("shift")

def select_pageup():
    speak("selected ")
    pyautogui.keyDown("shift")
    pyautogui.keyDown("ctrl")
    pyautogui.press("pageup")
    pyautogui.keyUp("ctrl")
    pyautogui.keyUp("shift")

def select_pagedown():
    speak("selected")
    pyautogui.keyDown("shift")
    pyautogui.keyDown("ctrl")
    pyautogui.press("pagedown")
    pyautogui.keyUp("ctrl")
    pyautogui.keyUp("shift")







    


def undo():
    speak("undo completed")
    pyautogui.hotkey("ctrl", "z")  

def redo():
    speak("redo completed")
    pyautogui.hotkey("ctrl", "y")  


def press_tab():
    speak("tab")
    pyautogui.press("tab")

def move_to_next_window():
    speak("sure sir.. opening next software")
    pyautogui.hotkey("alt", "tab")

def show_all_windows_in_computer():
    speak("showing all softwares that currently activated")
    pyautogui.hotkey("win", "tab")

def minimize_all_software():
    speak("minimizing all software or windows")
    pyautogui.hotkey("win", "d")
    speak("minimized")

def save_file():
    speak("saved")
    pyautogui.hotkey("ctrl", "s")

def resize():
    speak("resizing on this window")
    pyautogui.hotkey("win", "down")

def fullscreen():
    speak("fullscreened")
    pyautogui.hotkey("win", "up")










    


def wishme_last_shutdown():
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        loading_speak("Sure Sir..!")
        speak("System is Shutting  Down")
        speak("good bye sir, have a nice day with sweet morning!")
        
        
    elif 12 <= hour < 18:
        loading_speak("Sure Sir..!")
        speak("System is Shutting  Down")
        speak("Good bye sir have a great day!")
        
    elif 18<= hour < 20: 
        loading_speak("Sure Sir..!")
        speak("System is Shutting  Down")
        speak("Good bye sir see you soon.")
    else:
        loading_speak("Sure Sir..!")
        speak("System is Shutting  Down")
        speak("Good bye sir have a good night")

        
   

def create_new_folder(folder_name="New Folder"):
    """
    Create a new folder in the current working directory.
    If the folder already exists, it will add a number to make it unique.
    """
    current_location = os.getcwd()  # wherever Jarvis is running
    folder_path = os.path.join(current_location, folder_name)
    
    counter = 1
    original_folder_name = folder_name
    while os.path.exists(folder_path):
        folder_name = f"{original_folder_name} ({counter})"
        folder_path = os.path.join(current_location, folder_name)
        counter += 1
    
    os.makedirs(folder_path)
    speak(f"Folder '{folder_name}' has been created here.")
    speak(f"Folder created at: {folder_path}")

import psutil
import platform
import socket
import datetime

def get_system_info():
    uname = platform.uname()
    cpu_usage = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    battery = psutil.sensors_battery()
    ip = socket.gethostbyname(socket.gethostname())
    uptime = datetime.datetime.now() - datetime.datetime.fromtimestamp(psutil.boot_time())

    loading_speak(f"System information: The Operating system is {uname.system} {uname.release},")
    speak(f"Processor name is {uname.processor},")
    speak(f"The CPU is {cpu_usage}% used,")
    speak(f"The RAM is {ram.percent}% Used That means ({ram.used // (1024 ** 3)} GB total of {ram.total // (1024 ** 3)} GB),")
    speak(f"The Disk Space in use: {disk.percent}% and ({disk.free // (1024 ** 3)} GB free).")


def ip_address():
    ip = socket.gethostbyname(socket.gethostname()) 
    speak(f"The IP is '{ip}'")

def window_info():
    uname = platform.uname()
    speak(f"The Operating System is '{uname.system} {uname.release}'")

def processor_info():
    uname = platform.uname()
    speak(f"In this system {uname.processor} processor")

def cpu_info():
    cpu_usage = psutil.cpu_percent(interval=1)
    speak(f" CPU in use {cpu_usage}%")

def ram_info():
    ram = psutil.virtual_memory()
    speak(f"The Ram Usage {ram.percent}%. Ram Used ({ram.used // (1024 ** 3)}GB Total Of {ram.total // (1024 ** 3)}GB)")
    
    
    

def command_panel_check():
    loading_speak("Initiating Command Panel...")
    speak("All command checked")
    speak("System now fully operational")




def close_app(app_name):
    closed = False
    app_name = app_name.lower().replace(".exe", "").strip()

    for process in psutil.process_iter(['pid', 'name']):
        try:
            process_name = process.info['name'].lower().replace(".exe", "")
            # Match app name with process name
            if app_name in process_name:
                os.system(f"taskkill /f /pid {process.info['pid']} >nul 2>&1")
                loading_speak(f"Sir The {process.info['name']} is closed.")
                closed = True
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue

    if not closed:
        loading_speak(f"Sorry Sir, I couldn’t find any app named {app_name} running.")

def Interface():  
     eel.start(
        'assistant.html',
        mode='chrome',
        app_mode=True,
        port=0,
        block=True,
    )