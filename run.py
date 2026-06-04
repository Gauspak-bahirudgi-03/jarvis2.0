import random
import struct
import time
import webbrowser
import pvporcupine
import pyaudio
import pyautogui
import speech_recognition
import eel
import psutil
import datetime
import urllib
import plyer
import sys
import playsound
import pyttsx3
import os 
import multiprocessing


if sys.stdout is None:
    sys.stdout = open(os.devnull, "w")
if sys.stderr is None:
    sys.stderr = open(os.devnull, "w")



def startJarvis():
    from main import start
    from main import starting_speech 
    start()
    starting_speech()


def listenHotword():
    from engine.command import hotword
    hotword()


if __name__ == '__main__':
    multiprocessing.freeze_support()

    hotword_process = multiprocessing.Process(
        target = listenHotword,
        daemon = True
    )
    hotword_process.start()
    startJarvis()
    

    if hotword_process.is_alive():
        hotword_process.terminate()
        hotword_process.join()
