import tkinter as tk
from tkinter import simpledialog, messagebox
#message box creates popout boxes for messages, simpledialog creates popout boxes for input

# Create the main window (it will be hidden)
root = tk.Tk()
root.withdraw()  # Hide the main window

# Ask for the user's name
name = simpledialog.askstring("Input", "What is your name?")


# If name is provided, show greeting
if name:
    messagebox.showinfo ("Greeting", f"Hello, {name}! Welcome!")
else:
    messagebox.showinfo("Greeting", "Hello! Welcome!")

# Close the application
root.destroy()