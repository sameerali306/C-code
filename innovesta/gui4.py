import tkinter as tk
from tkinter import font
from tkinter import ttk

def update_message():
    """Updates the label text when the button is clicked."""
    # Combine the text or use a newline (\n) so both sentences show up
    improved_text = "I am coding...\nYou are playing a crucial role in the company!"
    message_label.config(text=improved_text)

# Initialize the main application window
root = tk.Tk()
root.title("GUI Program")
root.geometry("400x350")  # Slightly larger to fit the text comfortably
root.configure(bg="#f0f0f0")  # Clean, light gray background

# Custom font styles for better typography
title_font = ("Arial", 12, "bold")
button_font = ("Arial", 10, "bold")
display_font = ("Arial", 12, "italic")

# Header Label
header_label = tk.Label(
    root, 
    text="This is my new window in Python...", 
    font=title_font, 
    fg="#d9534f",  # Modern soft red
    bg="#f0f0f0"
)
header_label.pack(pady=20)

# Action Button
action_button = tk.Button(
    root,
    text="Click Me", 
    command=update_message, 
    font=button_font,
    fg="white", 
    bg="#5cb85c",  # Modern green
    activebackground="#4cae4c",  # Darker green when clicked
    activeforeground="white",
    padx=10,
    pady=5,
    cursor="hand2"  # Changes mouse cursor to a hand pointer
)
combo_var=tk.StringVar()
combo_box=ttk.Combobox(root, textvariable=combo_var)
combo_box["values"]=("sameer ali","faria hussain","shakeel aman")
combo_box.current(0)
combo_box.pack(pady=10)
action_button.pack(pady=15)

# Dynamic Display Label (where text appears)
message_label = tk.Label(
    root,
    text="", 
    font=display_font,
    fg="#333333",  # Dark gray for better readability
    bg="#f0f0f0",
    justify="center"
)
message_label.pack(pady=20)

# Start the application loop
root.mainloop()
