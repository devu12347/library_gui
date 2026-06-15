import tkinter as tk
from tkinter import messagebox

users = {}

# Login Function
def login():
    username = username_entry.get()
    password = password_entry.get()

    if username in users and users[username] == password:
        messagebox.showinfo("Success", "Login Successful")
    else:
        messagebox.showerror("Error", "Invalid Username or Password")


# Open Signup Window
def open_signup():

    signup_window = tk.Toplevel(root)
    signup_window.title("Sign Up")
    signup_window.geometry("300x200")

    tk.Label(signup_window, text="New Username").pack()
    new_user = tk.Entry(signup_window)
    new_user.pack()

    tk.Label(signup_window, text="New Password").pack()
    new_pass = tk.Entry(signup_window, show="*")
    new_pass.pack()

    def signup():
        username = new_user.get()
        password = new_pass.get()

        users[username] = password

        messagebox.showinfo("Success", "Account Created Successfully")
        signup_window.destroy()

    tk.Button(signup_window,
              text="Create Account",
              command=signup).pack(pady=10)


# Main Login Window
root = tk.Tk()
root.title("Login Page")
root.geometry("300x250")

tk.Label(root, text="Login Form",
         font=("Arial", 16)).pack(pady=10)

tk.Label(root, text="Username").pack()
username_entry = tk.Entry(root)
username_entry.pack()

tk.Label(root, text="Password").pack()
password_entry = tk.Entry(root, show="*")
password_entry.pack()

tk.Button(root,
          text="Login",
          command=login).pack(pady=5)

tk.Button(root,
          text="Sign Up",
          command=open_signup).pack(pady=5)

root.mainloop()