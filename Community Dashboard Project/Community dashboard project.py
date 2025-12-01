import pandas as pd 
import matplotlib.pyplot as plt
import sqlite3 as sql
import tkinter as Tk
import sys


# Tkinter stuff if needed
def tkinter():
    window = Tk.Tk()
    window.geometry("1920x1080")
    window.title("Project")
    window.configure(background="gray")
    label = Label(window,text="Hello World")
    label.pack(pady=20)
    window.mainloop()

 ### Allows user to create post ### 
def createpost():
    while True:
        title = input("Enter the notice title: ").strip()
        if title:
            break
        print("Title cannot be blank. Please enter a valid title.")

    while True:
        message = input("Enter the notice message: ").strip()
        if message:
            break
        print("Message cannot be blank. Please enter a valid message.")

    with open("notice_board.txt", "a") as file:
        file.write(f"Title: {title}\nMessage: {message}\n{'-'*40}\n")

    print("Notice was posted successfully!")

 ### Allows user to view all previous posts ### 
def viewposts():
    try:
        with open("notice_board.txt", "r") as file:
            content = file.read()
            print("\n --- Notice Board ---")
            print(content)
    except FileNotFoundError:
        print(" No notices found yet.")
 ### Tells user what can be found on the account page ###     


def account():
    print("\n --- Account Menu ---")
    username = input(" --- Please enter your username: ").strip()
    bio = input (" --- Please enter your bio here: ").strip()
    print("username: ", username)
    print("bio: ", bio)
    
    # Add more account-related features here if needed

 ### Exits the system ###     
def exit():
    sys.exit()



 ### Main Menu ### 
def main():
    while True:
        print("===============Welcome to the Community Notice Board===============")
        choice = input("Choose an action: \n(1) Create Post \n(2) View Posts \n(3) User Account \n(4) Exit \nEnter choice here: ")
        if choice == '1':
            createpost()
        elif choice == '2':
            viewposts()
        elif choice == '3':
            account()
        elif choice == '4':
            exit()

        
main()
