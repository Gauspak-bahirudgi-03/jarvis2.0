import os 
import eel 
import psutil
from engine.sound import *
from engine.command import *
from engine.battery_control import *



def resource_path(relative_path):
    try:
        base_path = sys._MIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path,relative_path)

@eel.expose
def get_system_stats():
    cpu = psutil.cpu_percent(interval=0.5)
    ram = psutil.virtual_memory().percent
    battery = psutil.sensors_battery()
    net = psutil.net_io_counters()
    
    return {
        "cpu": cpu,
        "ram": ram,
        "battery": battery.percent if battery else None,
        "net_sent": net.bytes_sent,
        "net_recv": net.bytes_recv
    }
def wishme():
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("Welcome back sir, Good morning!, how may i assist  you today")
        
    elif 12 <= hour < 18:
        speak("Welcome back sir; Good afternoon!, how may i assist  you today")
    elif 18 <= hour < 20:
         speak ("Welcome back sir; Good Evening!, how may i assist  you today")
    else:
        speak("Welcome back sir; how you remember me at night? ,  how may i assist  you")

def autofullscreen():
    pyautogui.hotkey("win", "up")

import warnings
warnings.filterwarnings("ignore")

@eel.expose
def starting_speech():
            loading_speak("Hi, wellcome back sir")

def start():
    eel.init("www")

    @eel.expose
    def init():
        eel.hideLoader()
  
        autofullscreen()
        playAssistantSound()
        
        
        time.sleep(8)
        eel.MidLoader()
        time.sleep(1)
        typingSound()
        speak1("wellcome")
        eel.hideStart()
        time.sleep(1)
        jarvisSound()
        #time.sleep(8)
        speak1("wellcome back sir..!")

        
   


    eel.start(
        'l.html',
        mode='chrome',
        app_mode=True,
        port=0,
        block=True,
    )

    
