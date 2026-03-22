from cryptography.fernet import Fernet
import os

# Constants for file paths
KEY_FILE = "key.key"
PASSWORD_FILE = "passwords.txt"


# Function to generate and save a key
def write_key():
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as key_file:
        key_file.write(key)


# Function to load the key, generate if missing
def load_key():
    if not os.path.exists(KEY_FILE):
        print("Encryption key not found. Generating a new one...")
        write_key()
    with open(KEY_FILE, "rb") as file:
        return file.read()


# Load the key and initialize Fernet
key = load_key()
fer = Fernet(key)


# View saved passwords
def view():
    if not os.path.exists(PASSWORD_FILE):
        print("No passwords saved yet.")
        return

    with open(PASSWORD_FILE, 'r') as f:
        for line in f:
            data = line.strip()
            if "|" not in data:
                continue
            user, enc_pwd = data.split("|")
            try:
                dec_pwd = fer.decrypt(enc_pwd.encode()).decode()
                print(f"User: {user} | Password: {dec_pwd}")
            except Exception as e:
                print(f"Failed to decrypt password for {user}: {e}")


# Add a new password
def add():
    name = input('Account Name: ').strip()
    pwd = input("Password: ").strip()

    if "|" in name or "|" in pwd:
        print("Character '|' is not allowed in input.")
        return

    with open(PASSWORD_FILE, 'a') as f:
        encrypted = fer.encrypt(pwd.encode()).decode()
        f.write(f"{name}|{encrypted}\n")
    print("Password added successfully.")


# Main loop
while True:
    mode = input("\nChoose an option - view, add, or q (quit): ").lower()
    if mode == "q":
        break
    elif mode == "view":
        view()
    elif mode == "add":
        add()
    else:
        print("Invalid option. Please enter 'view', 'add', or 'q'.")
