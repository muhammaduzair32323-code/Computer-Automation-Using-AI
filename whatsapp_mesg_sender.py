import pywhatkit
from speak_lib import speak
import speech_recognition as sr

recognizer = sr.Recognizer()
mic = sr.Microphone()



def sendWhatsAppMesg(name, recognizer, mic, contacts):
    """ Send a WhatsApp message to a saved contact """
    if name in contacts:
        recipient_number = contacts[name]
        speak(f"What message do you want to send to {name}?")
        print(f"Waiting for the message to send to {name}...")

        while True:
            try:
                with mic as source:
                    message_audio = recognizer.listen(source)
                message = recognizer.recognize_google(message_audio).lower()

                if "message is" in message:
                    final_message = message.replace("message is ", "").strip()

                    speak(f"Sending message to {name}...")
                    pywhatkit.sendwhatmsg_instantly(recipient_number, final_message)
                    speak("Message sent successfully!")
                    break
                else:
                    speak("Please start with 'message is' before your message.")

            except sr.UnknownValueError:
                speak("I didn't understand. Please repeat the message.")

    else:
        speak(f"Sorry, {name} is not in contacts.")