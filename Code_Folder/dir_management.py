import os
from pathlib import Path # need OS module to manipulate path directories and to manage paths (), we require pathlib module as well.


listOfDirectories = { # this dictionary will store the directory names as keys and their associated file formats as values in a list.
                     
    "Picture_Folder": [".jpeg", ".jpg", ".gif", ".png"],
    "Video_Folder": [".wmv", ".mov", ".mp4", ".mpg", ".mpeg", ".mkv"],
    "Zip_Folder": [".iso", ".tar", ".gz", ".rz", ".7z", ".dmg", ".rar", ".zip"],
    "Music_Folder": [".mp3", ".msv", ".wav", ".wma"],
    "PDF_Folder": [".pdf"],
    "Code_Folder": [".py", ".js", ".html", ".css", ".java", ".cpp", ".c"]
} 



File_Format_Dictionary = { # this dictionary comprehension will create a new dictionary where each file format is mapped to its corresponding directory name.
      final_file_extension: directory # File_Format_Dictionary is the dictionary, final_file_format is the key, and directory is the value.
      for directory, file_format_stored in listOfDirectories.items() # the first for loop iterates over each key-value pair in the listOfDirectories dictionary,
      for final_file_extension in file_format_stored  # and the second for loop iterates over each file format in the list of file formats. to select each file forma
} 

def organizer(): # this function will organize files in the current working directory based on their file formats.
    
    for entry in os.scandir(): # entry here is each file or directory in the current working directory, for loop will iterate over each entry.
       
        if entry.is_dir(): # if the entry is a directory, we will skip it 
            continue # and move to the next entry in the loop.
         # if the entry is a file, we will proceed to the next step.
         
        file_path = Path(entry.name) # create a Path object for the file entry using just the filename.
        final_file_extension = file_path.suffix.lower() # get the file extension (suffix) of the file and convert it to lowercase.
        # 
        # lowercase is used to ensure that the file extension comparison is case-insensitive.
        
        if final_file_extension in File_Format_Dictionary: # check if the file extension is in the File_Format_Dictionary.
            directory_path = Path(File_Format_Dictionary[final_file_extension]) # get the directory name associated with the file format from the File_Format_Dictionary.  
            directory_path.mkdir(exist_ok=True) # create the directory if it doesn't exist. exist_ok=True prevents an error if the directory already exists.
            file_path.rename(directory_path / file_path.name) # move the file to the corresponding directory using Path methods.
        
    
    # Create "Other_Folder" for unorganized files
    other_folder = Path("Other_Folder")
    try:
        other_folder.mkdir(exist_ok=True)
    except OSError as e:
        print(f"Failed to create Other_Folder: {e}")
    
    # Second loop to move files with unrecognized formats to "Other_Folder"
    for entry in os.scandir(): # iterate over each entry in the current working directory.
        
        if entry.is_dir(): # skip directories
            continue
            
        try: # try block to handle any potential errors that may arise during the file operations.
            file_path = Path(entry.name) # create a Path object using just the filename
            final_file_extension = file_path.suffix.lower()
            
            # If file extension is not recognized and file is not already in a organized folder
            if final_file_extension not in File_Format_Dictionary:
                destination = other_folder / file_path.name
                
                # Check if destination file already exists to avoid overwriting
                if destination.exists():
                    print(f"Warning: {destination} already exists, skipping {file_path.name}")
                    continue
                    
                file_path.rename(destination) # move the file to the "Other_Folder" directory
                print(f"Moved {file_path.name} to Other_Folder")
                
        except OSError as e: # catch OSError for file operations
            print(f"Failed to move {entry.name}: {e}")
             
if __name__ == "__main__": 
    organizer() # call the organizer function to execute the file organization process.