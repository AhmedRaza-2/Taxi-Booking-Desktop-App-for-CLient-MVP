import tkinter as tk
from tkinter import ttk, messagebox
class Driver:
    def __init__(self):
        self.name = None
        self.vehicle_number = None
        self.contact_number = None
        self.assigned_trips = []

    def register(self, name, vehicle_number, contact_number):
        if not name or not vehicle_number or not contact_number:
            return "All fields are required for registration!"
        self.name = name
        self.vehicle_number = vehicle_number
        self.contact_number = contact_number
        with open("drivers.txt", "a") as file:
            file.write(f"{self.name},{self.vehicle_number},{self.contact_number}\n")
        return f"Driver {name} registered successfully!"

    def viewAssignedTripsByName(self, driver_name):
        try:
            if not driver_name:
                return "Please provide a driver name!"
            with open("bookings.txt", "r") as file:
                self.assigned_trips = [
                    line.strip() for line in file.readlines()
                  if line.strip().split(",")[-2].strip().lower() == driver_name.strip().lower()
                ]
                return self.assigned_trips or "No assigned trips found for this driver!"
        except FileNotFoundError:
         return "No bookings found!"

def openDriverDashboard():
    driver = Driver()

    def registerDriver():
        name = name_entry.get()
        vehicle_number = vehicle_entry.get()
        contact_number = contact_entry.get()
        result = driver.register(name, vehicle_number, contact_number)
        messagebox.showinfo("Registration", result)
        resetRegistrationFields()

    def viewAssignedTrips():
        driver_name = assigned_trips_contact_entry.get()
        trips_table.delete(*trips_table.get_children())
        if not driver_name.strip():
            messagebox.showinfo("Warning", "Please enter a driver name to search!")
            return
        trips = driver.viewAssignedTripsByName(driver_name)
        if isinstance(trips, str):
            trips_table.insert("", "end", values=("N/A", trips))
        else:
            for idx, trip in enumerate(trips, start=1):
                trips_table.insert("", "end", values=(idx, trip))

    def resetRegistrationFields():
        name_entry.delete(0, tk.END)
        vehicle_entry.delete(0, tk.END)
        contact_entry.delete(0, tk.END)

    root = tk.Tk()
    root.title("Driver Dashboard")
    root.geometry("1000x800")
    root.configure(bg="#e6f7ff")

    style = ttk.Style()
    style.theme_use("clam")
    style.configure("TButton", padding=8, font=("Helvetica", 12), background="#007acc", foreground="white")

    style.configure("TLabel", font=("Helvetica", 11), background="#e6f7ff")
    style.configure("Treeview", font=("Helvetica", 10), padding=5, rowheight=30)
    style.configure("Treeview.Heading", background="#007acc", foreground="white", font=("Helvetica", 12))

    title_label = tk.Label(root, text="Driver Dashboard", font=("Helvetica", 24, "bold"), bg="#e6f7ff", fg="#333")
    title_label.pack(pady=20)

    main_frame = tk.Frame(root, bg="#e6f7ff")
    main_frame.pack(fill="x", padx=20, pady=10)

    reg_frame = tk.Frame(main_frame, bg="#e6f7ff", pady=10, padx=10, highlightbackground="#ddd", highlightthickness=1)
    reg_frame.grid(row=0, column=0, padx=20, pady=10, sticky="n")

    tk.Label(reg_frame, text="Driver Name:", font=("Helvetica", 12), bg="#e6f7ff").grid(row=0, column=0, padx=10,
                                                                                        pady=5, sticky="w")
    name_entry = ttk.Entry(reg_frame, width=30)
    name_entry.grid(row=0, column=1, padx=10, pady=5)

    tk.Label(reg_frame, text="Vehicle Number:", font=("Helvetica", 12), bg="#e6f7ff").grid(row=1, column=0, padx=10,
                                                                                           pady=5, sticky="w")
    vehicle_entry = ttk.Entry(reg_frame, width=30)
    vehicle_entry.grid(row=1, column=1, padx=10, pady=5)

    tk.Label(reg_frame, text="Contact Number:", font=("Helvetica", 12), bg="#e6f7ff").grid(row=2, column=0, padx=10,
                                                                                           pady=5, sticky="w")
    contact_entry = ttk.Entry(reg_frame, width=30)
    contact_entry.grid(row=2, column=1, padx=10, pady=5)

    register_button = ttk.Button(reg_frame, text="Register Driver", command=registerDriver)
    register_button.grid(row=3, column=1, padx=10, pady=10, sticky="e")

    trips_frame = tk.Frame(main_frame, bg="#e6f7ff", pady=10, padx=10, highlightbackground="#ddd", highlightthickness=1)
    trips_frame.grid(row=0, column=1, padx=20, pady=10, sticky="n")

    tk.Label(trips_frame, text="Enter Driver Name to Search:", font=("Helvetica", 12), bg="#e6f7ff").grid(row=0, column=0, padx=10,
                                                                                             pady=5, sticky="w")
    assigned_trips_contact_entry = ttk.Entry(trips_frame, width=30)
    assigned_trips_contact_entry.grid(row=0, column=1, padx=10, pady=5)

    search_button = ttk.Button(trips_frame, text="View Assigned Trips", command=viewAssignedTrips)
    search_button.grid(row=1, column=1, padx=10, pady=10, sticky="e")

    trips_table_frame = tk.Frame(root, bg="#e6f7ff", pady=10, padx=10)
    trips_table_frame.pack(fill="both", padx=20, pady=20)

    tk.Label(trips_table_frame, text="Assigned Trips:", font=("Helvetica", 14), bg="#e6f7ff").grid(row=0, column=0,sticky="w")

    columns = ("No.", "Trip Details")
    trips_table = ttk.Treeview(trips_table_frame, columns=columns, show="headings")
    for col in columns:
        trips_table.heading(col, text=col)
        trips_table.column(col, stretch=True, anchor="center")
    trips_table.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")
    root.mainloop()
if __name__ == "__main__":
    openDriverDashboard()