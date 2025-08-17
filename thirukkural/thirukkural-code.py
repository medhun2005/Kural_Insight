import json
import pyttsx3
from gtts import gTTS
import os
import time
import pygame  


def load_thirukkural(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        return json.load(file)

engine = pyttsx3.init()

pygame.mixer.init()

def get_kural(kural_data, number):
    for kural in kural_data["kural"]:
        if kural["Number"] == number:
            text = f"""Kural {number}:
{ kural["Line1"] }
{ kural["Line2"] }

Meaning: { kural["Translation"] }
Explanation: { kural["explanation"] }

Transliteration:
{ kural["transliteration1"] }
{ kural["transliteration2"] }
"""
            print(text)  # Display on screen

            # Speak Tamil Kural using gTTS (Save & Play)
            tamil_text = f"{kural['Line1']} {kural['Line2']}"
            tts = gTTS(tamil_text, lang="ta")
            tts.save("kural_tamil.mp3")

            # Play Tamil first using pygame
            pygame.mixer.music.load("kural_tamil.mp3")
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():  # Wait until the Tamil audio finishes
                time.sleep(1)

            # Small pause before English speech
            time.sleep(1)

            # Speak English meaning using pyttsx3 (Starts after Tamil)
            engine.say(text)
            engine.runAndWait()
            return

    print("Kural not found! Please enter a valid number.")
    engine.say("Kural not found! Please enter a valid number.")
    engine.runAndWait()

# Main function to get user input
def main():
    kural_data = load_thirukkural("E:\\MI\\thirukkural\\thirukkural.json")  # Path to your uploaded file
    print("Welcome! Enter a Kural number to hear it in Tamil and English. Type 'exit' to quit.")

    while True:
        try:
            num = input("Enter Kural Number (or 'exit' to quit): ")
            if num.lower() == 'exit':
                print("Thank you! Have a great day.")
                engine.say("Thank you! Have a great day.")
                engine.runAndWait()
                break
            num = int(num)
            get_kural(kural_data, num)
        except ValueError:
            print("Invalid input! Please enter a valid number.")
            engine.say("Invalid input! Please enter a valid number.")
            engine.runAndWait()

# Run the script
if __name__ == "__main__":
    main()
