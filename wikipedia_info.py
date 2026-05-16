import wikipedia
from speak_lib import speak

def get_wikipedia_info(topic):
    try:
        info = wikipedia.summary(topic , sentences = 2)
        speak(info)

    except wikipedia.exceptions.DisambiguationError:
        speak("multiple records founds please be more specific.")
    except wikipedia.exceptions.PageError:
        speak("no result found regarding this topic.")