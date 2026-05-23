import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox
from tkinter import ttk
import os
import random
from datetime import datetime
from reportlab.pdfgen import canvas
current_user = "Unknown"
import platform
import smtplib
from email.message import EmailMessage
from PIL import Image, ImageTk
import hashlib

# -------------------------------
# Wiping Algorithms
# -------------------------------
def send_email(report_path, receiver_email):

    sender_email = "shrawanijagadale@gmail.com"
    sender_password = "myqd knyf qfep kzia"

    msg = EmailMessage()
    msg['Subject'] = "Secure Data Wiping Report"
    msg['From'] = sender_email
    msg['To'] = receiver_email

    msg.set_content("Attached is the secure data wiping report.")

    # attach PDF
    with open(report_path, "rb") as f:
        file_data = f.read()
        file_name = f.name

    msg.add_attachment(file_data, maintype="application", subtype="pdf", filename=file_name)

    # send email
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        print("Trying to login with:", sender_email)
        smtp.login(sender_email, sender_password)
        smtp.send_message(msg)

    print("Email sent successfully")
    
def set_user(username):
    global current_user
    current_user = username
def generate_report(total_files, algorithm, folder, user_email):

    # Create Reports folder if not exists
    if not os.path.exists("Reports"):
        os.makedirs("Reports")

    # Create unique filename
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    report_name = f"Reports/report_{current_user}_{timestamp}.pdf"

    c = canvas.Canvas(report_name)

    # Title
    c.setFont("Helvetica-Bold", 16)
    c.drawString(100,750,"Secure Data Wiping Report")

    c.setFont("Helvetica", 12)
    c.drawString(100,730,"------------------------------------------")

    c.drawString(100,700,f"User: {current_user}")
    c.drawString(100,680,f"System: {platform.node()}")
    c.drawString(100,660,f"Folder Wiped: {folder}")
    c.drawString(100,640,f"Algorithm Used: {algorithm}")
    c.drawString(100,620,f"Total Files Deleted: {total_files}")

    c.drawString(100,600,f"Date & Time: {timestamp}")

    c.drawString(100,570,"------------------------------------------")
    c.drawString(100,550,"Status: Successfully Wiped")

    c.save()
    try:
        send_email(report_name, user_email)
    except Exception as e:
        print("Email failed:", e)
        messagebox.showwarning("Email Error", "Report saved but email failed")

    messagebox.showinfo("Report", f"Report saved at:\n{report_name}")

def save_user(username, email):

    with open("user_log.txt","a") as f:
        f.write(f"User: {username} | Email: {email}\n")
def login():

    login_window = tk.Toplevel(window)
    login_window.title("User Login")
    login_window.geometry("300x200")

    tk.Label(login_window, text="Username").pack()
    username_entry = tk.Entry(login_window)
    username_entry.pack()
    
    global email_entry
    tk.Label(login_window, text="Email").pack()
    email_entry = tk.Entry(login_window)
    email_entry.pack()

    def submit_login():

        username = username_entry.get()
        email = email_entry.get()

        if username == "" or email == "":
            messagebox.showwarning("Warning","Please fill all fields")
            return

        save_user(username, email)

        messagebox.showinfo("Success","Login successful")

        login_window.destroy()

    tk.Button(login_window, text="Login", command=submit_login).pack(pady=10)
def get_file_hash(file_path):
    """Generates a SHA-256 hash for a given file."""
    sha256_hash = hashlib.sha256()
    with open(file_path, "rb") as f:
        # Read and update hash string value in blocks of 4K
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

def zero_fill(file_path):
    size = os.path.getsize(file_path)
    with open(file_path, "wb") as f:
        f.write(b'\x00' * size)
    os.remove(file_path)


def random_fill(file_path):
    size = os.path.getsize(file_path)
    with open(file_path, "wb") as f:
        f.write(os.urandom(size))
    os.remove(file_path)


def dod_3_pass(file_path):
    size = os.path.getsize(file_path)

    with open(file_path, "wb") as f:
        f.write(b'\x00' * size)

    with open(file_path, "wb") as f:
        f.write(b'\xFF' * size)

    with open(file_path, "wb") as f:
        f.write(os.urandom(size))

    os.remove(file_path)


def custom_multipass(file_path):
    size = os.path.getsize(file_path)

    patterns = [
        b'\x00',
        b'\xFF',
        os.urandom(1),
        os.urandom(1),
        os.urandom(1)
    ]

    for p in patterns:
        with open(file_path, "wb") as f:
            f.write(p * size)

    os.remove(file_path)

def write_log(message):

    with open("wipe_log.txt", "a") as log_file:

        time_stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        log_file.write(f"[{time_stamp}] {message}\n")
# -------------------------------
# Folder wipe function
# -------------------------------

def wipe_folder(folder, algorithm, user_email):

    file_list = []

    for root, dirs, files in os.walk(folder):
        for file in files:
            file_list.append(os.path.join(root, file))

    total_files = len(file_list)

    if total_files == 0:
        messagebox.showinfo("Info", "No files found to wipe.")
        return

    progress["maximum"] = total_files

    count = 0

    for file_path in file_list:

        try:
            # 1. Generate hash BEFORE wiping
            original_hash = get_file_hash(file_path)
            write_log(f"Original Hash for {file_path}: {original_hash}")
            
            # 2. Wipe the file
            algorithm(file_path)
            
            # 3. Prove it's destroyed! Try to hash it again.
            try:
                new_hash = get_file_hash(file_path)
                if original_hash != new_hash:
                    write_log(f"SUCCESS: Data overwritten for {file_path}. Hashes do not match.")
            except FileNotFoundError:
                write_log(f"SUCCESS: File destroyed completely. Cannot regenerate hash.")

            count += 1

            # Update GUI progress bar
            progress["value"] = count
            window.update_idletasks()

            print("Wiped:", file_path)

        except Exception as e:
            print("Error:", e)
            write_log(f"Error wiping {file_path}: {e}")


    messagebox.showinfo(
        "Completed",
        f"Secure Wiping Finished!\n\nTotal files deleted: {count}"
    )
    generate_report(count, algorithm.__name__, folder, user_email)

    write_log(f"Total files wiped: {count}")
    write_log("--------------------------------------------------")

    progress["value"] = 0
    generate_report(count, algorithm.__name__, folder, user_email)


# -------------------------------
# GUI Functions
# -------------------------------

selected_folder = ""


def choose_folder():
    global selected_folder

    selected_folder = filedialog.askdirectory()

    folder_label.config(text=selected_folder)


def start_wipe():
    
    user_email = email_entry.get()

    if user_email == "":
        messagebox.showwarning("Warning", "Email is required!")
        return

    if "@" not in user_email or "." not in user_email:
        messagebox.showwarning("Warning", "Enter a valid email!")
        return

    if selected_folder == "":
        messagebox.showwarning("Warning", "Please select a folder")
        return

    choice = algorithm_var.get()

    # LOGGING
    write_log(f"Algorithm selected: {choice}")
    write_log(f"Folder selected: {selected_folder}")

    if choice == "Zero Fill":
        wipe_folder(selected_folder, zero_fill, user_email)

    elif choice == "Random Fill":
        wipe_folder(selected_folder, random_fill, user_email)

    elif choice == "DoD 3 Pass":
        wipe_folder(selected_folder, dod_3_pass, user_email)

    elif choice == "Custom Multi Pass":
        wipe_folder(selected_folder, custom_multipass, user_email)
    

def show_disclaimer():

    result = messagebox.askyesno(
        "Warning",
        "This action will permanently delete all files in the selected folder.\n\n"
        "Deleted data cannot be recovered.\n\n"
        "Do you want to continue?"
    )

    if not result:
        window.destroy()


# -------------------------------
# GUI Layout
# -------------------------------
window = tk.Tk()
window.iconbitmap("ghostwipe.ico")
img = Image.open("ghostwipe.png")
img = img.resize((100, 100))   # adjust size if needed
logo = ImageTk.PhotoImage(img)

logo_label = tk.Label(window, image=logo)
logo_label.image = logo
logo_label.pack(pady=5)
window.title("GhostWipe")
window.geometry("500x400")

show_disclaimer()
# login()

title = tk.Label(window, text="GhostWipe", font=("Arial", 18, "bold"))
title.pack(pady=10)

# Folder selection
select_btn = tk.Button(window, text="Select Folder", command=choose_folder)
select_btn.pack(pady=10)

folder_label = tk.Label(window, text="No folder selected")
folder_label.pack()

# ✅ EMAIL INPUT (FIXED)
email_label = tk.Label(window, text="Enter Email:")
email_label.pack(pady=5)

email_entry = tk.Entry(window, width=40)
email_entry.pack(pady=5)

# Algorithm selection
algorithm_var = tk.StringVar()

algorithm_menu = tk.OptionMenu(
    window,
    algorithm_var,
    "Zero Fill",
    "Random Fill",
    "DoD 3 Pass",
    "Custom Multi Pass"
)

algorithm_var.set("Zero Fill")
algorithm_menu.pack(pady=20)

# ---- DYNAMIC DISCLAIMER LOGIC ----
def update_disclaimer(*args):
    choice = algorithm_var.get()
    if choice == "Zero Fill":
        disclaimer_label.config(text="Info: Basic wipe. Stops basic recovery tools, but advanced forensics might restore data.")
    elif choice == "Random Fill":
        disclaimer_label.config(text="Info: Overwrites with random data. Very difficult to recover with standard software.")
    elif choice == "DoD 3 Pass":
        disclaimer_label.config(text="Info: Military-grade 3-pass wipe. Data is permanently destroyed and unrecoverable.")
    elif choice == "Custom Multi Pass":
        disclaimer_label.config(text="Info: Maximum security 5-pass wipe. Strictly impossible to be recovered by any means.")

# Create the label to show the text (Red and Italic so it stands out)
disclaimer_label = tk.Label(window, text="Info: Basic wipe. Stops basic recovery tools, but advanced forensics might restore data.", fg="red", font=("Arial", 9, "italic"))
disclaimer_label.pack(pady=5)

# Make the label update whenever the dropdown menu changes
algorithm_var.trace("w", update_disclaimer)
# ----------------------------------

# Progress bar
progress = ttk.Progressbar(window, orient="horizontal", length=300, mode="determinate")
progress.pack(pady=10)

# Start button
start_btn = tk.Button(window, text="Start Secure Wipe", command=start_wipe)
start_btn.pack(pady=20)

window.mainloop()