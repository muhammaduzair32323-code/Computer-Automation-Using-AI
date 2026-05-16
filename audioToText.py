import speech_recognition as sr
import sys
import pyttsx3
from word2number import w2n
import re
from apps_open import *
from copy_n_move_files import *
from ctrl_vol_n_brightness import *
from gemini_responses import *
from pc_control import *
from speak_lib import speak
from system_info_n_intro import *
from whatsapp_mesg_sender import *
from wikipedia_info import *



recognizer = sr.Recognizer()
mic = sr.Microphone()
engine = pyttsx3.init()
engine.setProperty('rate', 150)
engine.setProperty('volume', 1.0)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)

genai.configure(api_key="")

contacts = {
    "hamza": "",
    "ubaid": ""
}

with mic as source:
    print("Calibrating with Sound...!")
    recognizer.adjust_for_ambient_noise(source)

while True:
    try:
        print("Waiting for wake word ('Hey Friday')...")
        
        with mic as source:
            audio = recognizer.listen(source)

        text = recognizer.recognize_google(audio).lower()

        if "hey friday" in text:
            speak("Yes, how can I assist you?")

            while True:
                print("Listening for a command...")

                try:
                    with mic as source:
                        command_audio = recognizer.listen(source)

                    command = recognizer.recognize_google(command_audio).lower()

                    if "open" in command:
                        app_name = command.replace("open ", "").strip()
                        openApps(app_name)

                    elif "send message to" in command:
                        name = command.replace("send message to ", "").strip()
                        
                        sendWhatsAppMesg(name, recognizer, mic, contacts)

                    elif "search wikipedia for" in command:
                        topic = command.replace("search wikipedia for ", "").strip()
                        get_wikipedia_info(topic)

                    elif "shutdown my pc" in command or "restart my pc" in command or "lock my screen" in command:
                        pc_control(command, mic, recognizer)

                    elif "change volume to" in command:
                        try:
                            volume_text = command.replace("change volume to ", "").strip()
                            match = re.search(r'\d+', volume_text)
                            if match:
                                volume_level = int(match.group())
                            else:
                                volume_level = w2n.word_to_num(volume_text)
                            if 0 <= volume_level <= 100:
                                control_volume(volume_level)
                            else:
                                speak("please specify volume between 0 to 100")
                        except ValueError:
                            speak("sorry i did not understand the volume level.")
                    
                    elif "change brightness to" in command:
                        brightness_level = command.replace("change brightness to ", "").strip().lower()
                        if brightness_level in ["very low", "low", "mid", "high", "very high", "full"]:
                            set_brightness_level(brightness_level)
                        else:
                            speak("please say low, mid or high brightness level.")
                    
                    elif "cpu usage" in command or "ram usage" in command:
                        system_status()
                    
                    elif "friday what is " in command or "who is" in command or "when did" in command:
                        query = command.replace("hey friday what is ","").replace("who is","").replace("when did","").strip()
                        if query:
                            response = gemini_chat_response(query)
                            speak(response)
                            print(response)
                        else:
                            speak("sorry i did not found any information about this")

                    elif "who are you" in command.lower() or "introduction" in command.lower():
                        intro_response = give_intro()
                        speak(intro_response)
                    
                    elif "copy" in command or "move" in command:
                        listen_copy_and_move(command)

                        
                    elif "ok bye" in command:
                        speak("Goodbye!")
                        sys.exit()

                    elif "stop listening" in command:  
                        speak("Okay, I will wait for 'Hey Assistant' again.")
                        break  

                    else:
                        speak(f"You said: {command}")

                except sr.UnknownValueError:
                    speak("I didn't understand that. Can you say it again?")
                except sr.RequestError:
                    speak("API request error!")

    except sr.UnknownValueError:
        print("Didn't catch that. Listening again...")
    except sr.RequestError:
        print("API request error!")
