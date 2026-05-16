from speak_lib import speak
import os
import speech_recognition as sr

recognizer = sr.Recognizer()
mic = sr.Microphone()

def pc_control(command, mic, recognizer):
    speak(f"Are you sure you want to {command}? Say 'confirm' or 'cancel'.")

    while True:  
        with mic as source:  
            print("Listening for confirmation...")  
            confirmation_audio = recognizer.listen(source)

        try:
            confirmation = recognizer.recognize_google(confirmation_audio).lower()
            print(f"DEBUG: Heard - {confirmation}")  

            if "confirm" in confirmation:
                if "shutdown" in command:
                    speak("Shutting down your PC.")
                    os.system("shutdown /s /t 1")

                elif "restart" in command:
                    speak("Restarting your PC.")
                    os.system("shutdown /r /t 1")

                elif "lock" in command:
                    speak("Locking your screen.")
                    os.system("rundll32.exe user32.dll,LockWorkStation")
                
                break 

            elif "cancel" in confirmation:
                speak("Okay, cancelled.")
                break  

            else:
                speak("I didn't understand your response. Please say 'confirm' or 'cancel'.")
                print("DEBUG: Misheard, asking again...")  

        except sr.UnknownValueError:
            speak("I couldn't hear you properly. Please say 'confirm' or 'cancel'.")
            print("DEBUG: Could not recognize speech, retrying...")  