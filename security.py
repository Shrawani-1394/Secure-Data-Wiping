import getpass
import ctypes
import smtplib
from email.mime.text import MIMEText

# ===============================
# 🔐 AUTHORIZATION SETTINGS
# ===============================

AUTHORIZED_USER = "shrawani"   # change to your Windows username

# ===============================
# 📧 EMAIL SETTINGS
# ===============================

SENDER_EMAIL = "your_email@gmail.com"
APP_PASSWORD = "your_app_password"
RECEIVER_EMAIL = "your_email@gmail.com"


# ===============================
# 🔐 USER CHECK
# ===============================

def check_user():
    current_user = getpass.getuser()

    if current_user != AUTHORIZED_USER:
        print("❌ Unauthorized user! Access denied.")
        exit()
    else:
        print(f"✅ Access granted for user: {current_user}")


# ===============================
# 🔐 ADMIN CHECK
# ===============================

def check_admin():
    try:
        is_admin = ctypes.windll.shell32.IsUserAnAdmin()
    except:
        is_admin = False

    if not is_admin:
        print("❌ Run as Administrator required!")
        exit()
    else:
        print("✅ Admin privileges confirmed")


# ===============================
# 📧 EMAIL ALERT
# ===============================

def send_alert(file_name):
    subject = "⚠️ Secure Wiper Alert"
    body = f"File deleted: {file_name}"

    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = SENDER_EMAIL
    msg['To'] = RECEIVER_EMAIL

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(SENDER_EMAIL, APP_PASSWORD)
        server.send_message(msg)
        server.quit()

        print("📧 Alert email sent!")

    except Exception as e:
        print("❌ Email failed:", e)