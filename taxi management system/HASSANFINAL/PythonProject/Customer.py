import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import os

class Customer:
    def __init__(self):
        self.customers_file = "customers.txt"
        self.bookings_file = "bookings.txt"
        self.registered_customers = self.loadCustomers()
        self.bookings = self.loadBookings()

    def loadCustomers(self):
        customers = {}
        if os.path.exists(self.customers_file):
            with open(self.customers_file, "r") as file:
                for line in file:
                    data = line.strip().split(",")
                    if len(data) == 4:
                        phone, name, address, email = data
                        customers[phone] = {"Name": name, "Address": address, "Email": email}
        return customers

    def saveCustomers(self):
        with open(self.customers_file, "w") as file:
            for phone, info in self.registered_customers.items():
                line = f"{phone},{info['Name']},{info['Address']},{info['Email']}\n"
                file.write(line)

    def loadBookings(self):
        bookings = {}
        if os.path.exists(self.bookings_file):
            with open(self.bookings_file, "r") as file:
                for line in file:
                    data = line.strip().split(",")
                    if len(data) >= 6:
                        phone = data[0]
                        name = data[1]
                        pickup = data[2]
                        dropoff = data[3]
                        date = data[4]
                        time = data[5]

                        driver = data[6] if len(data) > 6 else ""
                        driver = "" if driver.strip().upper() in ["N/A", "ASSIGNED"] else driver.strip()

                        if phone not in bookings:
                            bookings[phone] = []
                        bookings[phone].append({
                            "Name": name,
                            "Pickup": pickup,
                            "Dropoff": dropoff,
                            "Date": date,
                            "Time": time,
                            "Driver": driver
                        })
                    else:
                        print(f"Invalid booking data format: {line.strip()}")  # Print if the format is completely off
        return bookings

    def saveBookings(self):
        with open(self.bookings_file, "w") as file:
            for phone, booking_list in self.bookings.items():
                for booking in booking_list:
                    line = (
                        f"{phone},{booking['Name']},{booking['Pickup']},"
                        f"{booking['Dropoff']},{booking['Date']},{booking['Time']},{booking['Driver']}\n"
                    )
                    file.write(line)

    def register(self, name, address, phone, email):
        if not name or not address or not phone or not email:
            return "All fields are required!"
        if phone in self.registered_customers:
            return f"Phone number {phone} is already registered!"
        self.registered_customers[phone] = {"Name": name, "Address": address, "Email": email}
        self.bookings[phone] = []
        self.saveCustomers()
        return f"Customer {name} registered successfully!"

    def bookTaxi(self, phone, pickup, dropoff, date, time):
        if not pickup or not dropoff or not date or not time:
            return "Please enter all fields to book a taxi."
        if phone not in self.registered_customers:  # Check in registered_customers
            return f"Customer not found! {phone}!"
        customer_name = self.registered_customers[phone]["Name"]

        booking = {
            "Name": customer_name,
            "Pickup": pickup,
            "Dropoff": dropoff,
            "Date": date,
            "Time": time,
            "Driver": ""
        }
        if phone not in self.bookings:
            self.bookings[phone] = []
        self.bookings[phone].append(booking)
        self.saveBookings()
        return "Taxi booked successfully!"

    def viewBookings(self, phone):
        if phone not in self.registered_customers:
            return f"Customer not found with phone {phone}!"
        if phone not in self.bookings or not self.bookings[phone]:
            return "No bookings found for this customer yet."  # Or an empty list []
        else:
            return self.bookings[phone]


def openCustomerDashboard():
    customer = Customer()

    def registerCustomer():
        name = name_entry.get()
        address = address_entry.get()
        phone = phone_entry.get()
        email = email_entry.get()
        result = customer.register(name, address, phone, email)
        messagebox.showinfo("Registration", result)
        resetRegistrationFields()

    def bookTaxi():
        phone = booking_phone_entry.get()
        pickup = pickup_entry.get()
        dropoff = dropoff_entry.get()
        date = date_entry.get()
        time = time_entry.get()
        result = customer.bookTaxi(phone, pickup, dropoff, date, time)
        messagebox.showinfo("Booking", result)
        resetBookingFields()

    def viewBookings():
        phone = view_phone_entry.get()
        bookings = customer.viewBookings(phone)
        bookings_table.delete(*bookings_table.get_children())
        if isinstance(bookings, str):
            messagebox.showinfo("Bookings", bookings)
        else:
            for idx, booking in enumerate(bookings, start=1):
                bookings_table.insert("", "end", values=(
                    idx,
                    booking["Pickup"],
                    booking["Dropoff"],
                    booking["Date"],
                    booking["Time"],
                    booking["Driver"] if booking["Driver"] else "Not Assigned"
                ))

    def resetRegistrationFields():
        name_entry.delete(0, tk.END)
        address_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)

    def resetBookingFields():
        pickup_entry.delete(0, tk.END)
        dropoff_entry.delete(0, tk.END)
        date_entry.delete(0, tk.END)
        time_entry.delete(0, tk.END)

    root = tk.Tk()
    root.title("Customer Dashboard")
    root.geometry("1000x800")
    root.configure(bg="#e6f7ff")

    style = ttk.Style()
    style.theme_use("clam")
    style.configure("TButton", padding=8, font=("Helvetica", 12), background="#007acc", foreground="white")
    style.configure("TLabel", font=("Helvetica", 11))
    style.configure("Treeview", font=("Helvetica", 10), padding=5, rowheight=30)
    style.configure("Treeview.Heading", background="#007acc", foreground="white", font=("Helvetica", 12))

    title_label = tk.Label(root, text="Customer Dashboard", font=("Helvetica", 24, "bold"), bg="#e6f7ff", fg="#333")
    title_label.pack(pady=20)

    main_frame = tk.Frame(root, bg="#e6f7ff")
    main_frame.pack(fill="x", padx=20, pady=10)

    reg_frame = tk.Frame(main_frame, bg="#e6f7ff", pady=10, padx=10, highlightbackground="#ddd", highlightthickness=1)
    reg_frame.grid(row=0, column=0, padx=20, pady=10, sticky="n")

    tk.Label(reg_frame, text="Name:", font=("Helvetica", 12), bg="#e6f7ff").grid(row=0, column=0, padx=10, pady=5, sticky="w")
    name_entry = ttk.Entry(reg_frame, width=30)
    name_entry.grid(row=0, column=1, padx=10, pady=5)

    tk.Label(reg_frame, text="Address:", font=("Helvetica", 12), bg="#e6f7ff").grid(row=1, column=0, padx=10, pady=5, sticky="w")
    address_entry = ttk.Entry(reg_frame, width=30)
    address_entry.grid(row=1, column=1, padx=10, pady=5)

    tk.Label(reg_frame, text="Phone:", font=("Helvetica", 12), bg="#e6f7ff").grid(row=2, column=0, padx=10, pady=5, sticky="w")
    phone_entry = ttk.Entry(reg_frame, width=30)
    phone_entry.grid(row=2, column=1, padx=10, pady=5)

    tk.Label(reg_frame, text="Email:", font=("Helvetica", 12), bg="#e6f7ff").grid(row=3, column=0, padx=10, pady=5, sticky="w")
    email_entry = ttk.Entry(reg_frame, width=30)
    email_entry.grid(row=3, column=1, padx=10, pady=5)

    register_button = ttk.Button(reg_frame, text="Register", command=registerCustomer)
    register_button.grid(row=4, column=1, padx=10, pady=10, sticky="e")

    book_frame = tk.Frame(main_frame, bg="#e6f7ff", pady=10, padx=10, highlightbackground="#ddd", highlightthickness=1)
    book_frame.grid(row=0, column=1, padx=20, pady=10, sticky="n")

    tk.Label(book_frame, text="Phone:", font=("Helvetica", 12), bg="#e6f7ff").grid(row=0, column=0, padx=10, pady=5, sticky="w")
    booking_phone_entry = ttk.Entry(book_frame, width=30)
    booking_phone_entry.grid(row=0, column=1, padx=10, pady=5)

    tk.Label(book_frame, text="Pickup Location:", font=("Helvetica", 12), bg="#e6f7ff").grid(row=1, column=0, padx=10, pady=5, sticky="w")
    pickup_entry = ttk.Entry(book_frame, width=30)
    pickup_entry.grid(row=1, column=1, padx=10, pady=5)

    tk.Label(book_frame, text="Dropoff Location:", font=("Helvetica", 12), bg="#e6f7ff").grid(row=2, column=0, padx=10, pady=5, sticky="w")
    dropoff_entry = ttk.Entry(book_frame, width=30)
    dropoff_entry.grid(row=2, column=1, padx=10, pady=5)

    tk.Label(book_frame, text="Date (YYYY-MM-DD):", font=("Helvetica", 12), bg="#e6f7ff").grid(row=3, column=0, padx=10, pady=5, sticky="w")
    date_entry = ttk.Entry(book_frame, width=30)
    date_entry.grid(row=3, column=1, padx=10, pady=5)

    tk.Label(book_frame, text="Time (HH:MM):", font=("Helvetica", 12), bg="#e6f7ff").grid(row=4, column=0, padx=10, pady=5, sticky="w")
    time_entry = ttk.Entry(book_frame, width=30)
    time_entry.grid(row=4, column=1, padx=10, pady=5)

    book_button = ttk.Button(book_frame, text="Book Taxi", command=bookTaxi)
    book_button.grid(row=5, column=1, padx=10, pady=10, sticky="e")

    # View Bookings Section
    view_frame = tk.Frame(root, bg="#e6f7ff", pady=10, highlightbackground="#ddd", highlightthickness=1)
    view_frame.pack(fill="x", padx=20, pady=20)

    tk.Label(view_frame, text="Search Bookings by Phone:", font=("Helvetica", 12), bg="#e6f7ff").grid(row=0, column=0, padx=10, pady=5, sticky="w")
    view_phone_entry = ttk.Entry(view_frame, width=40)
    view_phone_entry.grid(row=0, column=1, padx=10, pady=5)

    search_button = ttk.Button(view_frame, text="Search", command=viewBookings)
    search_button.grid(row=0, column=2, padx=10, pady=5)

    columns = ("No.", "Pickup", "Dropoff", "Date", "Time", "Driver")
    bookings_table = ttk.Treeview(view_frame, columns=columns, show="headings", height=10)
    for col in columns:
        bookings_table.heading(col, text=col)
        bookings_table.column(col, stretch=True, anchor="center")
    bookings_table.grid(row=1, column=0, columnspan=3, padx=10, pady=10, sticky="nsew")

    root.mainloop()

if __name__ == "_main_":
    openCustomerDashboard()