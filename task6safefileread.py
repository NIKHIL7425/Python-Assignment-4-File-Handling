# Task 6: Read File Safely
import os

filename = input("Enter filename to open: ")

if os.path.exists(filename):

    with open(filename, "r") as file:
        print("\nFile Contents:")
        print(file.read())

else:
    print("File not found. Please check the filename.")
