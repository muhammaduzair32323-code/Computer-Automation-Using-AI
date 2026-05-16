from speak_lib import speak
import webbrowser as wb
import os


def openApps(app_name):
    if "youtube" in app_name:
        wb.open("https://www.youtube.com/")
        speak("Opening Youtube")
    
    elif "spotify" in app_name:
        os.startfile("spotify")
        speak("Opening Spotify")
    
    elif "chat gpt" in app_name:
        wb.open("https://chatgpt.com/")
        speak("Opening ChatGPT")

    else:
        speak(f"sorry i do not know how to open the {app_name}")