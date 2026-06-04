# --- Messages for natural conversation ---
import random

import time
import psutil

from engine.speech import speak


plug_in_msgs = [
    "Charger is plugged in, please confirm.",
    "Battery is charging, charger connected."
]
plug_out_msgs = [
    "Charger is unplugged.",
    "Battery is not charging, charger disconnected."
]

# --- State tracking ---
previous_state = None        # Charger state (plugged/unplugged)
last_alert_percent = None    # Last % alert spoken


def battery_monitor():
    """Continuously monitor battery and give alerts when needed."""
    global previous_state, last_alert_percent

    while True:
        battery = psutil.sensors_battery()
        if not battery:
            # No battery available (desktop PC) → just stop monitoring
            return

        percent = int(battery.percent)
        plugged = battery.power_plugged

        # --- Battery percentage alerts ---
        if percent <= 5 and last_alert_percent != "critical":
            speak(f"Critical warning Sir! Battery is only {percent} percent. "
                  f"System may shut down soon. Please plug in the charger immediately.")
            last_alert_percent = "critical"

        elif percent <= 10 and last_alert_percent != "low10":
            speak(f"Warning Sir, battery is only {percent} percent!")
            last_alert_percent = "low10"

        elif percent <= 25 and last_alert_percent != "low25":
            speak(f"Sir, battery is low at {percent} percent, please connect to charge.")
            last_alert_percent = "low25"

        elif percent == 50 and last_alert_percent != 50:
            speak(f"Sir, battery is at {percent} percent.")
            last_alert_percent = 50

        elif percent == 100 and plugged and last_alert_percent != "full":
            speak("Sir, battery fully charged. You should unplug the charger.")
            last_alert_percent = "full"

        # --- Charger plug/unplug alerts ---
        if plugged != previous_state:
            if plugged:
                speak(random.choice(plug_in_msgs))
            else:
                speak(random.choice(plug_out_msgs))
            previous_state = plugged

        time.sleep(60)  # check every 1 minute


def battery_status():
    """Give current battery status when asked."""
    battery = psutil.sensors_battery()
    if not battery:
        speak("Sir, You are in Desktop mode, there is no battery in desktop.")
        return

    percent = int(battery.percent)
    plugged = battery.power_plugged
    secs_left = battery.secsleft

    # Basic percentage
    speak(f"Sir, battery is at {percent} percent.")

    # Charger status
    if plugged:
        if percent == 100:
            speak("Battery is fully charged. Please unplug the charger.")
        else:
            speak("Charger is connected.")
    else:
        speak("Charger is not connected.")

    # Time remaining info
    if secs_left != psutil.POWER_TIME_UNLIMITED and secs_left != psutil.POWER_TIME_UNKNOWN:
        hrs, mins = divmod(secs_left // 60, 60)
        if plugged:
            speak(f"Battery will be fully charged in approximately {hrs} hours and {mins} minutes.")
        else:
            speak(f"Estimated time remaining is {hrs} hours and {mins} minutes.")



