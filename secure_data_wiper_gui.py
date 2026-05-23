import tkinter as tk
from tkinter import filedialog, messagebox
import os
import random
from secure_wiper import wipe_folder, zero_fill, random_fill, dod_3pass, custom_multipass

# ---------- GUI APPLICATION ----------

window = tk.Tk()
window.title("Secure Data Wiper")
window.geometry("500x350")

selected_folder = ""
algorithm_choice = tk.StringVar()


# ---------- Folder Selection ----------

def browse_folder():
    global selected_folder
    selected_folder = filedialog.askdirectory()
    folder_label.config(text=selected_folder)


# ---------- Start Wiping ----------

def start_wiping():
    if selected_folder == "":
        messagebox.showwarning("Warning", "Please select a folder")
        return

    choice = algorithm_choice.get()

    if choice == "zero":
        wipe_folder(selected_folder, zero_fill)

    elif choice == "random":
        wipe_folder(selected_folder, random_fill)

    elif choice == "dod":
        wipe_folder(selected_folder, dod_3pass)

    elif choice == "multi":
        wipe_folder(selected_folder, custom_multipass)

    else:
        messagebox.showwarning("Warning", "Please select an algorithm")
        return

    messagebox.showinfo("Success", "Secure wiping completed!")


# ---------- GUI COMPONENTS ----------

browse_button = tk.Button(window, text="Select Folder", command=browse_folder)
browse_button.pack(pady=5)

folder_label = tk.Label(window, text="No folder selected")
folder_label.pack(pady=5)
email_label = tk.Label(window, text="Enter Email:")
email_label.pack(pady=5)

email_entry = tk.Entry(window, width=40)
email_entry.pack(pady=5)
tk.Radiobutton(window, text="Zero Fill", variable=algorithm_choice, value="zero").pack()
tk.Radiobutton(window, text="Random Fill", variable=algorithm_choice, value="random").pack()
tk.Radiobutton(window, text="DoD 3-Pass", variable=algorithm_choice, value="dod").pack()
tk.Radiobutton(window, text="Custom Multi-Pass", variable=algorithm_choice, value="multi").pack()

start_button = tk.Button(window, text="Start Secure Wipe", command=start_wiping)
start_button.pack(pady=20)

window.mainloop()