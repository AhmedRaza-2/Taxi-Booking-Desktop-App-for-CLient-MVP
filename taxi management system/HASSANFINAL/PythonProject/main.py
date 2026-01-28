import tkinter as tk
from tkinter import messagebox
from Customer import openCustomerDashboard
from drivers import openDriverDashboard
from admin import openAdminDashboard

class taxiServiceApp:
    def __init__(self, main_window):
        self.main_window = main_window
        self.main_window.title("Taxi Service Application")
        self.main_window.geometry("900x500")
        self.main_window.config(bg="#e3f2fd")
        self.setupInterface()

    def setupInterface(self):
        self.header_label = tk.Label(
            self.main_window,
            text="Taxi Service System",
            font=("Verdana", 24, "bold"),
            bg="#e3f2fd",
            fg="#1565c0"
        )
        self.header_label.pack(pady=20)

        self.button_container = tk.Frame(self.main_window, bg="#e3f2fd")
        self.button_container.pack(pady=30)

        button_config = {
            "font": ("Verdana", 14),
            "bg": "#1e88e5",
            "fg": "white",
            "activebackground": "#1565c0",
            "relief": "raised",
            "width": 20,
            "height": 2
        }

        self.customer_btn = tk.Button(
            self.button_container, text="Customer Portal", command=self.launchCustomerPage, **button_config
        )
        self.customer_btn.grid(row=0, column=0, padx=20)

        self.driver_btn = tk.Button(
            self.button_container, text="Driver Portal", command=self.launchDriverPage, **button_config
        )
        self.driver_btn.grid(row=0, column=1, padx=20)

        self.admin_btn = tk.Button(
            self.button_container, text="Admin Panel", command=self.handleAdminLogin, **button_config
        )
        self.admin_btn.grid(row=0, column=2, padx=20)

        self.footer_label = tk.Label(
            self.main_window,
            text="\u00a9 2024 Taxi Service System",
            font=("Verdana", 10),
            bg="#e3f2fd",
            fg="#757575"
        )
        self.footer_label.pack(side="bottom", pady=15)

    def launchCustomerPage(self):
        try:
            openCustomerDashboard()
        except Exception as err:
            messagebox.showerror("Error", f"Unable to open customer portal: {err}")

    def launchDriverPage(self):
        try:
            openDriverDashboard()
        except Exception as err:
            messagebox.showerror("Error", f"Error to open driver dashboard: {err}")

    def launchAdminPanel(self):
        try:
            openAdminDashboard()
        except Exception as err:
            messagebox.showerror("Error", f"Unable to open admin panel: {err}")

    def verifyAdminCredentials(self, username, password):
        try:
            with open("admin_credential.txt", "r") as cred_file:
                for line in cred_file:
                    saved_username, saved_password = line.strip().split(":")
                    if username == saved_username and password == saved_password:
                        return True
            return False
        except FileNotFoundError:
            messagebox.showerror("Error", "Credentials file not found.")
            return False
        except Exception as err:
            messagebox.showerror("Error", f"Unable to access credentials file: {err}")
            return False

    def handleAdminLogin(self):
        self.login_window = tk.Toplevel(self.main_window)
        self.login_window.title("Admin Login")
        self.login_window.geometry("400x250")
        self.login_window.config(bg="#e3f2fd")

        login_label = tk.Label(self.login_window, text="Admin Login", font=("Verdana", 18), bg="#e3f2fd", fg="#1565c0")
        login_label.pack(pady=20)

        # Username input
        self.username_label = tk.Label(self.login_window, text="Username", font=("Verdana", 12), bg="#e3f2fd", fg="#1565c0")
        self.username_label.pack(pady=5)
        self.username_entry = tk.Entry(self.login_window, font=("Verdana", 12), width=30)
        self.username_entry.pack(pady=5)

        # Password input
        self.password_label = tk.Label(self.login_window, text="Password", font=("Verdana", 12), bg="#e3f2fd", fg="#1565c0")
        self.password_label.pack(pady=5)
        self.password_entry = tk.Entry(self.login_window, font=("Verdana", 12), width=30, show="*")
        self.password_entry.pack(pady=5)

        # Show Password Toggle
        self.show_pass_var = tk.IntVar()
        self.show_pass_checkbox = tk.Checkbutton(self.login_window, text="Show Password", variable=self.show_pass_var,
                                                  bg="#e3f2fd", fg="#1565c0", font=("Verdana", 10), command=self.togglePassword)
        self.show_pass_checkbox.pack(pady=5)

        # Login Button
        self.login_button = tk.Button(self.login_window, text="Login", font=("Verdana", 13), bg="#1e88e5", fg="white",
                                      activebackground="#1565c0", relief="raised", width=15, height=2, command=self.processAdminLogin)
        self.login_button.pack(pady=20)

    def togglePassword(self):
        if self.show_pass_var.get():
            self.password_entry.config(show="")
        else:
            self.password_entry.config(show="*")

    def processAdminLogin(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if username and password:
            if self.verifyAdminCredentials(username, password):
                messagebox.showinfo("Success", "Access Granted to admin panel!")
                self.launchAdminPanel()
                self.login_window.destroy()  # Close the login window
            else:
                messagebox.showerror("Error", "Invalid username or password.")
        else:
            messagebox.showwarning("Input Required", "Both username & password are required!!")

if __name__ == "__main__":
    root = tk.Tk()
    app = taxiServiceApp(root)
    root.mainloop()
