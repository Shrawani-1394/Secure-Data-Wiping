import os
import random

# Target pendrive (D:)
USB_PATH = "D:\\" 

# Number of overwrite passes
PASSES = 3


def overwrite_file(file_path):
    try:
        file_size = os.path.getsize(file_path)

        with open(file_path, "r+b") as f:
            # Pass 1: Write zeros
            f.seek(0)
            f.write(b'\x00' * file_size)

            # Pass 2: Write ones
            f.seek(0)
            f.write(b'\xFF' * file_size)

            # Pass 3: Write random data
            f.seek(0)
            f.write(os.urandom(file_size))

        return True
    except Exception as e:
        print(f"Error overwriting {file_path}: {e}")
        return False


def wipe_usb(usb_path):
    print(f"Starting secure wipe on {usb_path}\n")

    for root, dirs, files in os.walk(usb_path):
        for name in files:
            file_path = os.path.join(root, name)

            print(f"Wiping file: {file_path}")

            if overwrite_file(file_path):
                os.remove(file_path)
                print(" -> File wiped and deleted\n")
            else:
                print(" -> Failed to wipe file\n")

    print("Secure wiping process completed.")


if __name__ == "__main__":
    if os.path.exists(USB_PATH):
        wipe_usb(USB_PATH)
    else:
        print("Pendrive not detected at D:\\")
