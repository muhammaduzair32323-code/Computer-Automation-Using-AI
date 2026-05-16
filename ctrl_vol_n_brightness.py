from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
import comtypes.client
import screen_brightness_control as sbc
from speak_lib import speak

def control_volume(level):
    try:
        comtypes.CoInitialize()
        devices = AudioUtilities.GetSpeakers()
        interface = devices.Activate(IAudioEndpointVolume._iid_, comtypes.CLSCTX_ALL, None)
        volume = interface.QueryInterface(IAudioEndpointVolume)
        volume.SetMasterVolumeLevelScalar(level / 100, None)
        speak(f"volume set to {level} percent")
    except Exception as e:
        speak("i could not change the volume.")
        print("Volume error",e)

def set_brightness_level(level):
    try:
        brightness_levels = {
            "very low" : 10,
            "low" : 30,
            "mid" : 50,
            "high" : 80,
            "full" : 100,
            "very high" : 100
        }
        if isinstance(level ,str):
            level = brightness_levels.get(level, 50)
        sbc.set_brightness(level)
        speak(f"brightness set to {level} percent")

    except Exception as e:
        speak("sorry i could not change the brightness.")
        print("Brightness error",e)