from engine.speech import speak
from engine.big_data import conversations
import random

def handle_conversation(query):
    query = query.lower()
    for keys, responses in conversations.items():
        if query in keys:
            response = random.choice(responses)
            speak(response)
            return True
    return False
