import tkinter as tk
from tkinter import messagebox
import json
import os
from PIL import Image, ImageTk
from auth import is_strong_password

# file to store users
USER_FILE = "users.json"

# create file if not exists
if not os.path.exists(USER_FILE):
    with open(USER_FILE, "w") as f:
        json.dump({}, f)


# register function
def register():
    username = entry_user.get()
    password = entry_pass.get()

    # ---- NEW PASSWORD STRENGTH CHECK ----
    if not is_strong_password(password):
        messagebox.showerror("Weak Password", "Password must contain:\n- Minimum 8 chars\n- 1 uppercase letter\n- 1 lowercase letter\n- 1 number\n- 1 special character")
        return
    # -------------------------------------

    with open(USER_FILE, "r") as f:
        users = json.load(f)

    if username in users:
        messagebox.showerror("Error", "User already exists")
        return

    users[username] = password

    with open(USER_FILE, "w") as f:
        json.dump(users, f)

    messagebox.showinfo("Success", "User Registered Successfully")


# login function
def login():
    username = entry_user.get()
    password = entry_pass.get()

    with open(USER_FILE, "r") as f:
        users = json.load(f)

    if username in users and users[username] == password:
        messagebox.showinfo("Success", "Login Successful")

        window.destroy()

        import secure_wipe_gui
        secure_wipe_gui.set_user(username)
    else:
        messagebox.showerror("Error", "Invalid Login")


# GUI window
window = tk.Tk()
window.iconbitmap("ghostwipe.ico")

# Load Logo
img = Image.open("ghostwipe.png")
img = img.resize((100, 100))   # adjust size if needed
logo = ImageTk.PhotoImage(img)

logo_label = tk.Label(window, image=logo)
logo_label.image = logo
logo_label.pack(pady=5)
window.title("GhostWipe")
window.geometry("300x200")
title = tk.Label(window, text="GhostWipe", font=("Arial", 18, "bold"))
tk.Label(window, text="Username").pack()
entry_user = tk.Entry(window)
entry_user.pack()

tk.Label(window, text="Password").pack()
entry_pass = tk.Entry(window, show="*")
entry_pass.pack()

tk.Button(window, text="Login", command=login).pack(pady=5)
tk.Button(window, text="Register", command=register).pack()

window.mainloop()
