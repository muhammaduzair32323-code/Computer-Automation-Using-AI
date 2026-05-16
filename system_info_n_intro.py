from speak_lib import speak
import psutil

def system_status():
    cpu_usage = psutil.cpu_percent(interval = 1)
    ram_usage = psutil.virtual_memory().percent
    speak(f"Your CPU usage is {cpu_usage} percent and RAM usage is {ram_usage} percent")

def give_intro():
    text = "My name is Friday, a personal AI assistant designed to assist with various tasks, much like Siri or Google Assistant. I was created by Muhammad Uzair, who has developed me to enhance productivity, provide information, and assist with daily activities in a seamless and efficient manner."
    return text