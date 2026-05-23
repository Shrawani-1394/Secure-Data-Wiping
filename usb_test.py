import os

# Pendrive drive letter (D:)
usb_path = "D:\\"

print("Checking pendrive access...\n")

# 1. Check if drive exists
if os.path.exists(usb_path):
    print(f"Pendrive detected at {usb_path}")

    # 2. List files (read access)
    files = os.listdir(usb_path)
    print("Files on pendrive:")
    for f in files:
        print(" -", f)

    # 3. Write test file
    test_file = os.path.join(usb_path, "access_test.txt")
    with open(test_file, "w") as file:
        file.write("Pendrive write access successful.")

    print("\nWrite test successful.")
else:
    print("Pendrive not detected. Please check the drive letter.")
