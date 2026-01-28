import tkinter as tk
from tkinter import ttk, messagebox
class Admin:
    def getCustomers(self):
        try:
            with open("customers.txt", "r") as file:
                return [line.strip() for line in file.readlines()]
        except FileNotFoundError:
            return []
    def getDrivers(self):
        try:
            with open("drivers.txt", "r") as file:
                return [line.strip() for line in file.readlines()]
        except FileNotFoundError:
            return []

    def getBookings(self):
        try:
            with open("bookings.txt", "r") as file:
                bookings = []
                for line in file.readlines():
                    line = line.strip()
                    if line:
                        parts = line.split(",")
                        booking = {
                            "phone": parts[0],
                            "name": parts[1],
                            "from": parts[2],
                            "to": parts[3],
                            "date": parts[4],
                            "time": parts[5],
                            "driver": "N/A",
                            "status": "N/A"
                        }
                        if len(parts) >= 7:
                            booking["driver"] = parts[6]
                        if len(parts) >= 8:
                            booking["status"] = parts[7]
                        bookings.append(booking)
                return bookings
        except FileNotFoundError:
            return []

    def updateBookings(self, bookings):
        with open("bookings.txt", "w") as file:
            for booking in bookings:
                file.write(
                    f"{booking['phone']},{booking['name']},{booking['from']},{booking['to']},"
                    f"{booking['date']},{booking['time']},{booking['driver']},{booking['status']}\n"
                )

def openAdminDashboard():
    admin = Admin()
    def refreshData():
        for table in [customer_list, driver_list, booking_list]:
            table.delete(*table.get_children())
        customers = admin.getCustomers()
        for i, customer in enumerate(customers, start=1):
            fields = customer.split(",")
            if len(fields) >= 4:
                contact, name, address, email = fields
                customer_list.insert("", "end", values=(i, contact, name, address, email))

        drivers = admin.getDrivers()
        for i, driver in enumerate(drivers, start=1):
            fields = driver.split(",")
            if len(fields) >= 3:
                driver_name, car_number, contact_info = fields
                driver_list.insert("", "end", values=(i, driver_name, car_number, contact_info))

        bookings = admin.getBookings()
        for i, booking in enumerate(bookings, start=1):
            try:  # Add a try-except block here
                booking_list.insert("", "end", values=(
                    i, booking["phone"], booking["name"], booking["from"], booking["to"],
                    booking["date"], booking["time"], booking["driver"], booking["status"]
                ))
            except Exception as e:  # Catch any exception during insert
                print(f"Error inserting booking {booking}: {e}")

        analytics_label.config(
            text=f"Total Customers: {len(customers)} | Total Drivers: {len(drivers)} | Total Bookings: {len(bookings)}"
        )
    def assignDriver():
        assign_window = tk.Toplevel(root)
        assign_window.title("Assign Driver")
        assign_window.geometry("400x250")

        bookings = admin.getBookings()
        drivers = admin.getDrivers()

        booking_options = [f"{b['phone']} - {b['name']}" for b in bookings]
        driver_options = [driver.split(",")[0] for driver in drivers]

        ttk.Label(assign_window, text="Select Booking:").pack(pady=10)
        booking_dropdown = ttk.Combobox(assign_window, values=booking_options, width=30)
        booking_dropdown.pack(pady=10)

        ttk.Label(assign_window, text="Select Driver:").pack(pady=10)
        driver_dropdown = ttk.Combobox(assign_window, values=driver_options, width=30)
        driver_dropdown.pack(pady=10)

        def confirmAssignment():
            selected_driver = driver_dropdown.get()
            if any(booking["driver"] == selected_driver for booking in bookings):
                messagebox.showwarning("Error", f"Driver {selected_driver} is already assigned to another booking.")
                return
            selected_booking = booking_dropdown.get()
            selected_driver = driver_dropdown.get()
            if selected_booking and selected_driver:
                phone_number = selected_booking.split(" - ")[0]
                for booking in bookings:
                    if booking["phone"] == phone_number:
                        booking["driver"] = selected_driver
                        booking["status"] = "Assigned"
                        break
                admin.updateBookings(bookings)
                refreshData()
                messagebox.showinfo("Success", f"Driver {selected_driver} has been assigned successfully!")
                assign_window.destroy()
            else:
                messagebox.showwarning("Error", "Please select both a booking and a driver.")

        ttk.Button(assign_window, text="Confirm Assignment", command=confirmAssignment).pack(pady=20)

    root = tk.Tk()
    root.title("Admin Dashboard")
    root.geometry("1000x800")
    root.configure(bg="#f4f4f9")

    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview", rowheight=30, font=("Helvetica", 10))
    style.configure("Treeview.Heading", font=("Helvetica", 11, "bold"), background="#007acc", foreground="white")

    # Setup Scrollable Frame
    canvas = tk.Canvas(root, bg="#f4f4f9")
    scroll_frame = tk.Frame(canvas, bg="#f4f4f9")
    scrollbar = ttk.Scrollbar(root, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)

    scrollbar.pack(side="right", fill="y")
    canvas.pack(fill="both", expand=True)
    canvas.create_window((0, 0), window=scroll_frame, anchor="nw")

    def on_frame_configure(event):
        canvas.configure(scrollregion=canvas.bbox("all"))

    scroll_frame.bind("<Configure>", on_frame_configure)

    assign_button = ttk.Button(scroll_frame, text="Assign Driver", command=assignDriver)
    assign_button.pack(pady=10)
    analytics_label = ttk.Label(scroll_frame, text="Loading data...", font=("Helvetica", 12), background="#f4f4f9")
    analytics_label.pack(pady=10)
    ttk.Label(scroll_frame, text="Customer List", font=("Helvetica", 14), background="#f4f4f9").pack(pady=5)
    customer_list = ttk.Treeview(scroll_frame, columns=("ID", "Contact", "Name", "Address", "Email"), show="headings")
    customer_list.heading("ID", text="ID")
    customer_list.column("ID", width=30)
    customer_list.heading("Contact", text="Contact")
    customer_list.column("Contact", width=150)
    customer_list.heading("Name", text="Name")
    customer_list.column("Name", width=100)
    customer_list.heading("Address", text="Address")
    customer_list.column("Address", width=200)
    customer_list.heading("Email", text="Email")
    customer_list.column("Email", width=200)
    customer_list.pack(fill="x", padx=10, pady=10)

    ttk.Label(scroll_frame, text="Driver List", font=("Helvetica", 14), background="#f4f4f9").pack(pady=5)
    driver_list = ttk.Treeview(scroll_frame, columns=("ID", "Driver Name", "Car Number", "Contact Info"),show="headings")
    driver_list.heading("ID", text="ID")
    driver_list.column("ID", width=30)
    driver_list.heading("Driver Name", text="Driver Name")
    driver_list.column("Driver Name", width=150)
    driver_list.heading("Car Number", text="Car Number")
    driver_list.column("Car Number", width=100)
    driver_list.heading("Contact Info", text="Contact Info")
    driver_list.column("Contact Info", width=150)
    driver_list.pack(fill="x", padx=10, pady=10)

    ttk.Label(scroll_frame, text="Booking List", font=("Helvetica", 14), background="#f4f4f9").pack(pady=5)
    booking_list = ttk.Treeview(scroll_frame,columns=("ID", "Phone", "Name", "From", "To", "Date", "Time", "Driver", "Status"),show="headings")
    booking_list.heading("ID", text="ID")
    booking_list.column("ID", width=30)
    booking_list.heading("Phone", text="Phone")
    booking_list.column("Phone", width=100)
    booking_list.heading("Name", text="Name")
    booking_list.column("Name", width=100)
    booking_list.heading("From", text="From")
    booking_list.column("From", width=200)
    booking_list.heading("To", text="To")
    booking_list.column("To", width=200)
    booking_list.heading("Date", text="Date")
    booking_list.column("Date", width=100)
    booking_list.heading("Time", text="Time")
    booking_list.column("Time", width=100)
    booking_list.heading("Driver", text="Driver")
    booking_list.column("Driver", width=100)
    booking_list.heading("Status", text="Status")
    booking_list.column("Status", width=100)
    booking_list.pack(fill="x", padx=10, pady=10)

    refresh_button = ttk.Button(scroll_frame, text="Refresh Data", command=refreshData)
    refresh_button.pack(pady=10)

    refreshData()
    root.mainloop()


if __name__ == "__main__":
    openAdminDashboard()
