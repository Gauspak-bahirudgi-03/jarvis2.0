import json
import random
import struct
import time
import webbrowser
import pvporcupine
import pyaudio
import pyautogui
import speech_recognition as sr
import eel
import screen_brightness_control as sbc
import sqlite3

from engine.big_data import *
from engine.config import ASSISTANT_NAME
from engine.battery_control import battery_status
from engine.control import *
from engine.conversation import handle_conversation

from engine.system_control import *
from engine.sound import errorSound, hotsound, typingSound
from engine.speech import *

con = sqlite3.connect("jarvis.db")
cursor = con.cursor()


def control_brightness(query):
    try:
        if "increase brightness" in query or "brightness increase" in query:
            current = sbc.get_brightness(display=0)[0]
            new = min(current + 20, 100)   # increase by 20%
            sbc.set_brightness(new)
            speak(f"Brightness increased to {new} percent")

        elif "decrease brightness" in query or "brightness decrease kar" in query or "brightness descrease kar" in query:
            current = sbc.get_brightness(display=0)[0]
            new = max(current - 20, 0)     # decrease by 20%
            sbc.set_brightness(new)
            speak(f"Brightness decreased to {new} percent")

        elif "set brightness" in query or "brightness set kar" in query or "brightness ko set kar" in query:
            speak("Tell me the brightness percentage")
            level = takecommand().lower()
            try:
                level = int(level)
                sbc.set_brightness(level)
                speak(f"Brightness set to {level} percent")
            except:
                speak("Sorry, I could not understand the number")

        elif "current brightness" in query or "brightness level kya hai" in query or "current brightness level" in query:
            current = sbc.get_brightness(display=0)[0]
            speak(f"Current brightness is {current} percent")

    except Exception as e:
        speak("Sorry sir, I could not change brightness")
        print(e)



def resource_path(relative_path):
    """
    Get absolute path to resource (PyInstaller compatible)
    """
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path) 

keyword_path = resource_path(
    "myjarvisenv/Lib/site-packages/pvporcupine/resources/keyword_files/windows/jarvis_windows.ppn"
)


# Assistant name
@eel.expose
def assistantName():
    name = ASSISTANT_NAME
    return name


@eel.expose
def personalInfo():
    try:
        cursor.execute("SELECT * FROM info")
        results = cursor.fetchall()
        jsonArr = json.dumps(results[0])
        eel.getData(jsonArr)
        return 1    
    except:
        print("no data")


@eel.expose
def updatePersonalInfo(name, designation, mobileno, email, city):
    cursor.execute("SELECT COUNT(*) FROM info")
    count = cursor.fetchone()[0]

    if count > 0:
        # Update existing record
        cursor.execute(
            '''UPDATE info 
               SET name=?, designation=?, mobileno=?, email=?, city=?''',
            (name, designation, mobileno, email, city)
        )
    else:
        # Insert new record if no data exists
        cursor.execute(
            '''INSERT INTO info (name, designation, mobileno, email, city) 
               VALUES (?, ?, ?, ?, ?)''',
            (name, designation, mobileno, email, city)
        )

    con.commit()
    personalInfo()
    return 1

def handle_intent(query):
    query = query.lower()
    for intent in intents.values():
        if any (q in query for q in intent["questions"]):
            intent["action"]()
            return 


def hotword():
    
    porcupine=None
    paud=None
    audio_stream=None
    try:
        fix_porcupine_dll_path()
        # pre trained keywords    
        porcupine = pvporcupine.create(keyword_paths=[keyword_path])
        paud=pyaudio.PyAudio()
        audio_stream=paud.open(rate=porcupine.sample_rate,channels=1,format=pyaudio.paInt16,input=True,frames_per_buffer=porcupine.frame_length)
        
        # loop for streaming
        while True:
            keyword=audio_stream.read(porcupine.frame_length)
            keyword=struct.unpack_from("h"*porcupine.frame_length,keyword)

            # processing keyword comes from mic 
            keyword_index=porcupine.process(keyword)

            # checking first keyword detetcted for not
            if keyword_index>=0:
                print("hotword detected")

                # pressing shorcut key win+j
                import pyautogui as autogui
                autogui.keyDown("win")
                autogui.press("j")
                time.sleep(2)
                autogui.keyUp("win")
                
    except Exception as e:
        print("🔥 Hotword error:", e)
        import traceback
        traceback.print_exc()


@eel.expose
def takecommand():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        eel.DisplayMessage('listening....')
        r.pause_threshold = 1
        r.adjust_for_ambient_noise(source)

        
        audio = r.listen(source, 10, 6)
        

    try:
        eel.DisplayMessage('recognizing....')
        query = r.recognize_google(audio, language='en-in')
        
        eel.DisplayMessage(query)
        time.sleep(2)
        

    except Exception as e:
        return ""

    return query.lower()





@eel.expose
def allCommands(message=1):

    if message == 1:
        query = takecommand()
        eel.senderText(query)
    else:
        query = message
        eel.senderText(query)
    try:
        handle_intent(query)
        if "show your Interface" in query:
            Interface()

    
        elif any(q in query for q in time_questions):
            current_time() 


        # shortcut keys
        elif any(q in query for q in minimize_this_window_questions):
            active_window = pyautogui.getActiveWindow()
            if active_window is not None:
                active_window.minimize()
                speak("software Minimized")
            else:
                speak("There is no software to minimize")

        
        elif any(q in query for q in close_all_Softwares_questions):
            speak("can not close SIR, This Command may close All Softwares but may be system will crash. So I can not do this.")
        

        elif any(q in query for q in play_song_error_questions):
                  loading_speak("can i play music")
                  answer = takecommand().lower()
                  if "yes play nasheed" in answer or "yes" in answer or "yes jarvis play nasheed" in answer or "yes jarvis" in answer:
                        song = random.randint(1,3)
                        if song == 1:
                            webbrowser.open("https://youtu.be/MdhjLM-99lQ?si=3-cm8jblOnPnMsWw")
                        elif song == 2:
                            webbrowser.open("https://youtu.be/MdhjLM-99lQ?si=3-cm8jblOnPnMsWw")
                        elif song == 3:
                            webbrowser.open("https://youtu.be/MdhjLM-99lQ?si=3-cm8jblOnPnMsWw")
                  else: 
                       
                       speak("Sorry Sir, I will not play music")

#for nasheed
        elif any(q in query for q in play_nasheed_questions): 
            loading_speak("Playing Nasheed")
            song = random.randint(1,3)
            if song == 1:
                webbrowser.open("https://youtu.be/MdhjLM-99lQ?si=3-cm8jblOnPnMsWw")
            elif song == 2:
                webbrowser.open("https://youtu.be/MdhjLM-99lQ?si=3-cm8jblOnPnMsWw")
            elif song == 3:
                webbrowser.open("https://youtu.be/MdhjLM-99lQ?si=3-cm8jblOnPnMsWw")


        elif any(q in query for q in my_folder_questions): 
               open_my_folder("E:\\01 GAUSPAK")

 
        elif any(q in query for q in open_folder_questions):
            open_specific_folder(query)


        elif any(q in query for q in volume_up_questions):
            volume_up()
            while True:
                ans = takecommand.lower()
                if "aur" in ans or "up" in ans or "again" in ans:
                    volume_up()
                else:
                    break
                    
        
        elif any(q in query for q in volume_down_questions):
            volume_down()
            while True:
                ans = takecommand().lower()
                if "aur" in ans or "down" in ans or "again" in ans:
                      volume_down()
                else:
                    break

        
        

        
        elif any(q in query for q in move_to_next_window_questions):
            move_to_next_window()
            while True:
                ans = takecommand().lower()
                if "aur" in ans or "next" in ans or "again" in ans:
                    move_to_next_window()
                else:
                    break
        
          
        elif any(q in query for q in undo_quetions):
            undo()
            while True:
                ans = takecommand().lower()
                if "aur" in ans or "undo" in ans or "again" in ans:
                      undo()
                else:
                    break

        elif any(q in query for q in redu_questions):
            redo()
            while True:
                ans = takecommand().lower()
                if "aur" in ans or "redo" in ans or "again" in ans:
                      redo()
                else:
                    break

        elif any(q in query for q in press_tab_questions):
            press_tab()
            while True:
                ans = takecommand().lower()
                if "aur" in ans or "tab" in ans or "again" in ans:
                      press_tab()
                else:
                    break

        elif any(q in query for q in press_enter_questions):
            press_enter()
            while True:
                ans = takecommand().lower()
                if "aur" in ans or "enter" in ans or "again" in ans:
                      press_enter()
                else:
                    break


        elif any(q in query for q in move_left_questions):
            move_left()
            while True:
                ans = takecommand().lower()
                if "aur" in ans or "left" in ans or "again" in ans or "left side" in ans:
                      move_left()
                else:
                    break


        elif any(q in query for q in move_right_question):
            move_right()
            while True:
                ans = takecommand().lower()
                if "aur" in ans or "right" in ans or "again" in ans:
                      move_right()
                else:
                    break

        elif any(q in query for q in move_up_questions):
            move_up()
            while True:
                ans = takecommand().lower()
                if "aur" in ans or "up" in ans or "again" in ans or "move up" in ans or "up side" in query:
                      move_up()
                else:
                    break

        elif any(q in query for q in move_down_questions):
            move_down()
            while True:
                ans = takecommand().lower()
                if "aur" in ans or "down" in ans or "again" in ans or "move down" in ans or "down side" in query:
                      move_down()
                else:
                    break

        elif any(q in query for q in press_home_questions):
            move_home()
            while True:
                ans = takecommand().lower()
                if "aur" in ans or "home" in ans or "again" in ans:
                      move_home()
                else:
                    break

        elif any(q in query for q in press_end_questions):
            move_end()
            while True:
                ans = takecommand().lower()
                if "aur" in ans or "end" in ans or "again" in ans:
                      move_end()
                else:
                    break


        elif any(q in query for q in press_page_up_questions):
            page_up()
            while True:
                ans = takecommand().lower()
                if "aur" in ans or "up" in ans or "again" in ans or "page up" in ans:
                      page_up()
                else:
                    break


        elif any(q in query for q in press_page_down_questions): 
            page_down()
            while True:
                ans = takecommand().lower()
                if "aur" in ans or "down" in ans or "again" in ans or "page down" in query:
                      page_down()
                else:
                    break

        elif "brightness" in query:
            control_brightness(query)
         

      

        elif "open" in query.lower() and "software" in query.lower():
            open_software(query)
            
        elif "website" in query.lower() or ".com" in query.lower() or ".org" in query.lower() or ".net" in query.lower():
            site = query.lower().replace("open", "").replace("website", "").strip()
            open_website(site)

# --- Software (with fallback to website) ---
        elif query.lower().startswith("open "):  
            app_name = query.lower().replace("open", "", 1).strip()
            if app_name:
                try:
                    loading_speak(f"Sure Sir, {app_name} is opening")
                    pyautogui.press("winleft")  
                    time.sleep(0.8)

                    pyautogui.typewrite(app_name, interval=0.05)
                    time.sleep(0.6)
                    pyautogui.press("enter")
                    speak(f"Sir {app_name} is opened")

                except Exception:
                    open_website(app_name)
            else:
                speak("Please specify what to open")
                        
            

        
    
        elif any(q in query for q in shutdown_questions):
             wishme_last_shutdown()
             shutdown()
        



        elif "create new folder" in query or  "new folder create kar" in query or  "make new folder" in query or  "folder bana" in query or  "folder create kar" in query or  "create folder" in query or  "new folder bana do" in query or  "naya folder create kar" in query or  "naya folder bana" in query or "please create new folder" in query or  "folder add kar" in query or  "add new folder" in query or  "new folder add kar" in query:  
            speak("sure sir creating a new folder")
            create_new_folder()

        elif "tell me the system information" in query or "system info" in query or "system information" in query or "give me specification of a sytem" in query:
            get_system_info()

        elif "tell ip address" in query or "what is my ip address" in query or "ip address kya hai bol mere pc ka" in query or "ip address kya hai bol mere laptop ka" in query or "what is my ip address" in query or "mera laptop ka ip addresss kay hia"  in query or "mere pc ka ip address kya hai" in query:
            ip_address()

        elif "ram usage" in query or "ram kitna use hua hai" in query or "how much rame used" in query or "tell me the ram usages" in query:
            ram_info()

        elif "cpu usage" in query or "how much cpu used" in query or "cpu usage in laptop" in query or "cpu uages in pc" in query or "cpu usage in computer" in query:
            cpu_info()

        elif "tell me the windows name" in query or "what is the windows name of my pc" in query or "what is the windows name of my laptop" in query or "which windows in my pc" in query or "which windows in my laptop" in query or "windwos name" in query:
            window_info()    

        elif "processor info" in query or "tell me the processor name" in query or "what is the name of processor" in query or "processor name" in query or "cpu name0" in query:
            processor_info()

        elif "command panel check" in query or "check the system" in query or "check the system is working properly" in query:
            command_panel_check()
 
    
        result = handle_conversation(query)
        if result:
             pass
        else:
            pass
        
       
         

    except:
        errorSound()
    
    eel.ShowHood()
   

