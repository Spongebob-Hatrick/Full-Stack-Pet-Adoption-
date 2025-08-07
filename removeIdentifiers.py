import os
import glob
import sys

def delete_identifier_files(directory):
    # Check if the directory exists
    if not os.path.isdir(directory):
        print(f"Error: Directory '{directory}' does not exist.")
        return

    # Use glob to find all files in the directory that contain 'IDENTIFIER'
    identifier_files = glob.glob(os.path.join(directory, "*Identifier*"))
    
    if not identifier_files:
        print("No files with 'IDENTIFIER' found.")
        return
    
    # Loop through and delete each identified file
    for file_path in identifier_files:
        try:
            os.remove(file_path)
            print(f"Deleted file: {file_path}")
        except Exception as e:
            print(f"Error deleting file {file_path}: {e}")

if __name__ == "__main__":
    # Check if directory path is provided as an argument
    if len(sys.argv) != 2:
        print("Usage: python delete_identifier_files.py <directory_path>")
    else:
        directory = sys.argv[1]
        delete_identifier_files(directory)
