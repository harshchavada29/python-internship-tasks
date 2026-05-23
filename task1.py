# ============================================
# Task 1 - Python File Handling & Automation
# Internship Project
# ============================================

# Import required modules
import os
import shutil

# try-except is used for error handling
try:

    # ----------------------------------------
    # STEP 1: Create and Write to a File
    # ----------------------------------------

    # Create a text file and write data into it
    file = open("sample.txt", "w")

    file.write("Hello, this is my internship task.\n")
    file.write("Learning Python file handling.\n")

    file.close()

    print("File created and data written successfully.")

    # ----------------------------------------
    # STEP 2: Read the File
    # ----------------------------------------

    file = open("sample.txt", "r")

    content = file.read()

    print("\nFile Content:")
    print(content)

    file.close()

    # ----------------------------------------
    # STEP 3: Rename the File
    # ----------------------------------------

    os.rename("sample.txt", "updated_sample.txt")

    print("\nFile renamed successfully.")

    # ----------------------------------------
    # STEP 4: Create New Folder
    # ----------------------------------------

    folder_name = "backup_folder"

    # Check if folder already exists
    if not os.path.exists(folder_name):
        os.mkdir(folder_name)

    # ----------------------------------------
    # STEP 5: Move File to Folder
    # ----------------------------------------

    shutil.move("updated_sample.txt", "backup_folder")

    print("File moved successfully.")

    # ----------------------------------------
    # STEP 6: Delete File
    # ----------------------------------------

    os.remove("backup_folder/updated_sample.txt")

    print("File deleted successfully.")

# ----------------------------------------
# Exception Handling
# ----------------------------------------

except FileNotFoundError:
    print("Error: File not found.")

except PermissionError:
    print("Error: Permission denied.")

except Exception as e:
    print("Some error occurred:", e)