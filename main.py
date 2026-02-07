from tkinter import *

# Func how convert mile to km
def convert_mile_to_km():
    miles = float(main_entries.get())
    km = round(miles * 1.60934)
    empty_label.config(text=f"{km}")

# Creating a window
window = Tk()
window.title("Mile to Km Converter")

# Create a Label
is_equal_label = Label(text="is equal to")
is_equal_label.grid(column=0, row=1)
is_equal_label.config(padx=20)
# is_equal_label.grid(column=0, row=1)

# Create a Miles Label
miles_label = Label(text="Miles", anchor="center", width=10)
miles_label.grid(column=2, row=0, sticky="s")

# Create a Km label
km_label = Label(text="Km", anchor="center", width=10)
km_label.grid(column=2, row=1)

# Empty Label
empty_label = Label(text="0")
empty_label.grid(column=1, row=1)

# Create a Entries
main_entries = Entry(width=10)
main_entries.grid(column=1, row=0, pady=(20, 0))

# Create a button
calculate_button = Button(text="Calculate", command=convert_mile_to_km)
calculate_button.grid(column=1, row=2, pady=(0, 20))




window.mainloop()