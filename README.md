# Secure-Data-Wiping
# GhostWipe: Reliable Data Removal for Reusing Renowned IT Resources

## 📌 Project Overview
GhostWipe is a secure data wiping system designed to permanently delete files and sensitive data from storage devices, ensuring that deleted information cannot be recovered using forensic recovery tools. The project helps users securely sanitize storage devices before reusing, donating, or disposing of them.

Traditional file deletion methods only remove file references, making data recoverable. GhostWipe solves this problem by using secure overwriting algorithms and multiple-pass deletion techniques.

---

## 🚀 Features
- Secure file deletion using overwriting techniques
- Multiple data wiping algorithms
- User authentication system
- Password strength validation
- File selection and deletion interface
- Report generation after wiping
- Email notification support
- Real-time monitoring of deletion process
- User-friendly GUI using Tkinter
- Logging of deletion operations

---

## 🛠️ Tech Stack

### Frontend
- Python Tkinter (GUI)
- PIL (Image handling)

### Backend
- Python

### Database / Storage
- JSON files (for user data and logs)

### Libraries Used
- `tkinter`
- `PIL`
- `json`
- `os`
- `ctypes`
- `getpass`
- `smtplib`
- `email.mime.text`
- Custom authentication module (`auth.py`)

---

## 🔐 Algorithms Used

### 1. Single Pass Overwriting
Data is overwritten once using random or fixed patterns.

### 2. Multi-Pass Overwriting
Files are overwritten multiple times for increased security.

### 3. Random Pattern Wiping
Random bits are written over the original data.

### 4. Verification Algorithm
Checks whether overwriting was successful.

### 5. Password Strength Validation
Ensures secure user authentication.

---

## 📂 Project Workflow

1. User opens the application
2. Login / Signup authentication
3. Password validation
4. Dashboard opens
5. User selects file for deletion
6. Secure wiping algorithm starts
7. Multiple overwrite passes executed
8. Verification of deletion
9. Report generation
10. Email notification sent
11. Logs updated

---

## 📸 Modules

### Authentication Module
- User registration
- Login validation
- Password strength checking

### Dashboard Module
- User interaction panel
- File selection

### Secure Wiping Module
- Overwrite algorithms
- Multi-pass deletion
- Verification

### Report Generation Module
- Generates deletion summary

### Notification Module
- Sends email alerts

---

## 📊 Mathematical Representation

W(F, A) = ∑(i=1 to n) ∑(j=1 to P) Overwrite(fi, patternj)

Where:

- **F** → Set of files
- **P** → Number of passes
- **patternj** → Overwriting pattern

---

## 💻 Installation

### Clone the repository
```bash
git clone https://github.com/Shrawani-1394/Secure-Data-Wiping.git
