# Prodigy_Internship
# Prodigy internship in Cyber Security

# 🔐 Caesar Cipher Encryption & Decryption Tool

A simple Python program that implements the **Caesar Cipher Algorithm** to encrypt and decrypt messages.

> ✨ “Security is not a product, but a process.” – Bruce Schneier  

---

## 📌 Project Overview

This project is a basic implementation of the **Caesar Cipher**, one of the oldest and simplest encryption techniques.

It allows users to:
- 🔒 Encrypt a message  
- 🔓 Decrypt a message  
- 🔢 Use a custom shift value  
- 🔤 Preserve uppercase and lowercase letters  
- 🧩 Keep spaces and special characters unchanged  

---

## 🛠️ Technologies Used

- 🐍 Python 3
- Built-in string methods
- ASCII value manipulation (`ord()` and `chr()` functions)

---

## ⚙️ How It Works

The Caesar Cipher shifts each alphabet letter by a fixed number (called a **shift value**) in the alphabet.

### 🔁 Encryption Formula:
(char_position + shift) % 26

### 🔄 Decryption Formula:
(char_position - shift) % 26

The program:
- Normalizes shift value using `shift % 26`
- Detects uppercase and lowercase letters
- Leaves non-alphabet characters unchanged

---

## ▶️ How to Run the Program

1️⃣ Make sure Python is installed on your system.  
2️⃣ Copy the code into a file named:

