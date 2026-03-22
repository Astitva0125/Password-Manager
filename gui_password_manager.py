import tkinter as tk
from tkinter import messagebox, ttk
from cryptography.fernet import Fernet
import os

# File paths
KEY_FILE = "key.key"
PASSWORD_FILE = "passwords.txt"

# Generate and save a key
def write_key():
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as key_file:
        key_file.write(key)

# Load the encryption key
def load_key():
    if not os.path.exists(KEY_FILE):
        write_key()
    with open(KEY_FILE, "rb") as key_file:
        return key_file.read()

# Initialize encryption
key = load_key()
fer = Fernet(key)

def save_password(account, password):
    if "|" in account or "|" in password:
        messagebox.showerror("Invalid Input", "Character '|' is not allowed.")
        return
    encrypted = fer.encrypt(password.encode()).decode()
    with open(PASSWORD_FILE, "a") as f:
        f.write(f"{account}|{encrypted}\n")
    messagebox.showinfo("Success", "Password saved!")
    account_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)
    load_passwords()

def load_passwords():
    passwords_tree.delete(*passwords_tree.get_children())
    if not os.path.exists(PASSWORD_FILE):
        return
    with open(PASSWORD_FILE, "r") as f:
        for line in f:
            data = line.strip()
            if "|" not in data:
                continue
            account, encrypted = data.split("|")
            try:
                decrypted = fer.decrypt(encrypted.encode()).decode()
            except:
                decrypted = "[Decryption Error]"
            passwords_tree.insert("", "end", values=(account, decrypted))

def toggle_password():
    if password_entry.cget('show') == '':
        password_entry.config(show='*')
        toggle_btn.config(text='👁️')
    else:
        password_entry.config(show='')
        toggle_btn.config(text='🙈')

def delete_password():
    selected = passwords_tree.selection()

    if not selected:
        messagebox.showwarning("Warning", "Please select a password to delete.")
        return

    # Get selected account
    item = passwords_tree.item(selected[0])
    account_to_delete = item['values'][0]

    if not os.path.exists(PASSWORD_FILE):
        return

    updated_lines = []

    with open(PASSWORD_FILE, "r") as f:
        for line in f:
            if "|" not in line:
                continue
            account, _ = line.strip().split("|", 1)

            # Keep all except selected
            if account != account_to_delete:
                updated_lines.append(line)

    # Rewrite file
    with open(PASSWORD_FILE, "w") as f:
        f.writelines(updated_lines)

    load_passwords()
    messagebox.showinfo("Success", "Password deleted!")


# --- UI ---
root = tk.Tk()
root.title("🔐 Password Manager")
root.geometry("520x450")
root.configure(bg="#f0f0f0")

style = ttk.Style(root)
style.theme_use('clam')
style.configure("TLabel", font=("Segoe UI", 11), background="#f0f0f0")
style.configure("TEntry", font=("Segoe UI", 11))
style.configure("TButton", font=("Segoe UI", 11), padding=5)
style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"))

add_frame = ttk.LabelFrame(root, text="Add New Password", padding=10)
add_frame.pack(padx=15, pady=10, fill="x")

ttk.Label(add_frame, text="Account:").grid(row=0, column=0, sticky="w")
account_entry = ttk.Entry(add_frame, width=30)
account_entry.grid(row=0, column=1, padx=5, pady=5)

ttk.Label(add_frame, text="Password:").grid(row=1, column=0, sticky="w")
password_entry = ttk.Entry(add_frame, width=30, show="*")
password_entry.grid(row=1, column=1, padx=5, pady=5, sticky="w")

toggle_btn = ttk.Button(add_frame, text='👁️', command=toggle_password, width=3)
toggle_btn.grid(row=1, column=2, padx=5)

add_btn = ttk.Button(add_frame, text="➕ Add Password", command=lambda: save_password(account_entry.get(), password_entry.get()))
add_btn.grid(row=2, column=0, columnspan=3, pady=10)
delete_btn=  ttk.Button(add_frame,text="Delete Selected",command=delete_password)
delete_btn.grid(row=3, column=0,columnspan=3, pady= 5)
view_frame = ttk.LabelFrame(root, text="Stored Passwords", padding=10)
view_frame.pack(padx=15, pady=10, fill="both", expand=True)

# Treeview with scrollbar
tree_frame = tk.Frame(view_frame)
tree_frame.pack(fill='both', expand=True)

passwords_tree = ttk.Treeview(tree_frame, columns=("Account", "Password"), show="headings")
passwords_tree.heading("Account", text="Account")
passwords_tree.heading("Password", text="Password")
passwords_tree.column("Account", width=180)
passwords_tree.column("Password", width=250)
passwords_tree.pack(side='left', fill='both', expand=True)

scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=passwords_tree.yview)
passwords_tree.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side='right', fill='y')

refresh_btn = ttk.Button(root, text="🔄 Refresh Passwords", command=load_passwords)
refresh_btn.pack(pady=8)

load_passwords()
root.mainloop()
