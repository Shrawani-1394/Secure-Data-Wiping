import os
import random
from security import check_user, check_admin, send_alert
from auth import register_user
check_user()
check_admin()

# ---------- Algorithm 1 : Zero Fill ----------
def zero_fill(file_path):
    try:
        size = os.path.getsize(file_path)

        with open(file_path, "wb") as f:
            f.write(b'\x00' * size)

        os.remove(file_path)
        print(f"Zero-filled and deleted: {file_path}")

    except Exception as e:
        print(f"Error with {file_path}: {e}")


# ---------- Algorithm 2 : Random Fill ----------
def random_fill(file_path):
    try:
        size = os.path.getsize(file_path)

        with open(file_path, "wb") as f:
            f.write(os.urandom(size))

        os.remove(file_path)
        print(f"Random-filled and deleted: {file_path}")

    except Exception as e:
        print(f"Error with {file_path}: {e}")


# ---------- Algorithm 3 : DoD 3 Pass ----------
def dod_3pass(file_path):
    try:
        size = os.path.getsize(file_path)

        with open(file_path, "r+b") as f:
            f.write(b'\x00' * size)
            f.seek(0)

            f.write(b'\xFF' * size)
            f.seek(0)

            f.write(os.urandom(size))

        os.remove(file_path)
        print(f"DoD wiped and deleted: {file_path}")

    except Exception as e:
        print(f"Error with {file_path}: {e}")


# ---------- Algorithm 4 : Custom Multi Pass ----------
def custom_multipass(file_path):
    try:
        size = os.path.getsize(file_path)

        with open(file_path, "r+b") as f:
            f.write(b'\x00' * size)
            f.seek(0)

            f.write(b'\xFF' * size)
            f.seek(0)

            f.write(os.urandom(size))
            f.seek(0)

            f.write(os.urandom(size))

        os.remove(file_path)
        print(f"Multi-pass wiped and deleted: {file_path}")

    except Exception as e:
        print(f"Error with {file_path}: {e}")

    # main execution

test_file = "D:\\TestData\\B1"

custom_multipass(test_file)

# Authentication step
username, password = register_user()

print(f"Welcome {username}")

# wipe entire folder

def wipe_folder(folder_path, algorithm_function):
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            file_path = os.path.join(root, file)

            algorithm_function(file_path)

            # 📧 Send alert after deletion
            send_alert(file_path)
            
# main execution

target_folder = "D:\\"

wipe_folder(target_folder, custom_multipass)


# ---------- interactive algorithm section ----------

print("Secure Data Wiping System")
print("Select Wiping Algorithm:")

print("1. Zero Fill")
print("2. Random Fill")
print("3. DoD 3-Pass")
print("4. Custom Multi-Pass")

choice = input("Enter your choice (1-4): ")

folder_path = input("Enter folder path to wipe (example: D:\\): ")
if choice == "1":
    wipe_folder(folder_path, zero_fill)

elif choice == "2":
    wipe_folder(folder_path, random_fill)

elif choice == "3":
    wipe_folder(folder_path, dod_3pass)

elif choice == "4":
    wipe_folder(folder_path, custom_multipass)

else:
    print("Invalid choice")