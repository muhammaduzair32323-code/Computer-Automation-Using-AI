from speak_lib import speak
import os
import shutil
import speech_recognition as sr
import easygui

recognizer = sr.Recognizer()
mic = sr.Microphone()

# Flags to track whether the user has already selected the source and destination
file_selected = False
folder_selected = False
source_path = None
destination_path = None

def open_file_picker():
    """Open a file dialog to select a file."""
    file_path = easygui.fileopenbox("Select a file to copy or move")
    return file_path

def open_folder_picker():
    """Open a folder dialog to select a folder."""
    folder_path = easygui.diropenbox("Select a folder to copy or move")
    return folder_path

def copy_move_file_or_folder(source, destination, is_folder=True):
    if not source or not destination:
        speak("Error: Incomplete details. Please specify the source and destination.")
        print("Error: Incomplete details.")
        return

    if not os.path.exists(source):
        speak(f"Error: The source does not exist.")
        print(f"Error: The source does not exist.")
        return

    try:
        if is_folder:  # Copy folder
            if os.path.isdir(source):
                destination_path = os.path.join(destination, os.path.basename(source))
                shutil.copytree(source, destination_path)
                confirmation_msg = f"Folder '{source}' copied to {destination}."
        else:  # Copy single file
            if os.path.isfile(source):
                shutil.copy2(source, destination)
                confirmation_msg = f"File '{source}' copied to {destination}."

        speak(confirmation_msg)
        print(confirmation_msg)

    except Exception as e:
        speak(f"Error while copying: {str(e)}")
        print(f"Error while copying: {str(e)}")

def listen_copy_and_move(command):
    global file_selected, folder_selected, source_path, destination_path

    if "copy folder" in command and not folder_selected:
        speak("Please select the folder to copy.")
        source_path = open_folder_picker()  # Open folder picker for source folder
        if not source_path:
            speak("No folder selected, returning to listening.")
            return  # Exit if no folder is selected

        speak("Please select the destination folder.")
        destination_path = open_folder_picker()  # Open folder picker for destination folder
        if not destination_path:
            speak("No destination folder selected, returning to listening.")
            return  # Exit if no destination folder is selected

        folder_selected = True
        copy_move_file_or_folder(source_path, destination_path, is_folder=True)
    
    elif "copy file" in command and not file_selected:
        speak("Please select the file to copy.")
        source_path = open_file_picker()  # Open file picker for source file
        if not source_path:
            speak("No file selected, returning to listening.")
            return  # Exit if no file is selected

        speak("Please select the destination folder.")
        destination_path = open_folder_picker()  # Open folder picker for destination folder
        if not destination_path:
            speak("No destination folder selected, returning to listening.")
            return  # Exit if no destination folder is selected

        file_selected = True
        copy_move_file_or_folder(source_path, destination_path, is_folder=False)

    elif folder_selected or file_selected:
        speak("You already selected a file or folder. I will not ask again.")

# You can call listen_copy_and_move(command) whenever you detect the user command for copying.
