import easygui

def test_file_picker():
    """Test the file picker dialog."""
    file_path = easygui.fileopenbox("Select a file")
    if file_path:
        print(f"File selected: {file_path}")
    else:
        print("No file selected.")

def test_folder_picker():
    """Test the folder picker dialog."""
    folder_path = easygui.diropenbox("Select a folder")
    if folder_path:
        print(f"Folder selected: {folder_path}")
    else:
        print("No folder selected.")

if __name__ == "__main__":
    # Test File Picker
    print("Testing File Picker...")
    test_file_picker()
    
    # Test Folder Picker
    print("\nTesting Folder Picker...")
    test_folder_picker()
