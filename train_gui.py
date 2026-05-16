import tkinter as tk
from tkinter import messagebox

# Train list
trains = [
    "12345 - Chennai → Bangalore (Seats: 20)",
    "67890 - Dindugal → Chennai (Seats: 15)",
    "11123 - Coimbatore → Bangalore (Seats: 21)",
    "13453 - Coimbatore → Chennai (Seats: 25)"

]

# Show trains
def show_trains():
    messagebox.showinfo("Available Trains", "\n".join(trains))

# Book ticket
def book_ticket():
    name = entry_name.get()
    train = entry_train.get()

    if name == "" or train == "":
        messagebox.showerror("Error", "Please enter your details")
    else:
        messagebox.showinfo("Great Success", f"Ticket booked!\nName: {name}\nTrain: {train}")

# Window
root = tk.Tk()
root.title("Train Booking App")
root.geometry("350x250")

# UI
tk.Label(root, text="🚆 Train Booking System", font=("Aptos", 18)).pack(pady=10)

tk.Label(root, text="Name").pack()
entry_name = tk.Entry(root)
entry_name.pack()

tk.Label(root, text="Train No").pack()
entry_train = tk.Entry(root)
entry_train.pack()

tk.Button(root, text="Show Trains", command=show_trains).pack(pady=10)
tk.Button(root, text="Book Ticket", command=book_ticket).pack()

root.mainloop()