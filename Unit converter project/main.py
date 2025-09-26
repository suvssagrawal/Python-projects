# from tkinter import *

# window = Tk()
# window.title("Mile to Km converter")
# # window.minsize(width=500, height=300)
# window

# # input box at column 4, row 3
# input = Entry(width=10)
# input.grid(column=1 , row= 0)


# # label at column 5, row 3
# label_miles = Label(text="Miles")
# label_miles.grid(column=2 , row=0)

# label_isqualto = Label(text="is equal to")
# label_isqualto.grid(column=0 , row=1)

# label_unit = Label(text="0")
# label_unit.grid(column=1 , row=1)

# label_kilometer = Label(text="km")
# label_kilometer.grid(column=2 , row=1)

# button = Button(text="calculate")
# button.grid(column=2 , row=1)

# window.mainloop()

from tkinter import *

window = Tk()
window.title("Mile to Km converter")

def calculate_km():
    miles = float(input.get())
    km = miles*1.609
    label_unit.config(text = f"{km}")


# Input box at column 1, row 0
input = Entry(width=10)
input.grid(column=1, row=0, padx=10, pady=10)

# "Miles" label at column 2, row 0
label_miles = Label(text="Miles")
label_miles.grid(column=2, row=0, padx=10, pady=10)

# "is equal to" label at column 0, row 1
label_isqualto = Label(text="is equal to")
label_isqualto.grid(column=0, row=1, padx=10, pady=10)

# Result label (default 0) at column 1, row 1
label_unit = Label(text="0")
label_unit.grid(column=1, row=1, padx=10, pady=10)

# "km" label at column 2, row 1
label_kilometer = Label(text="Km")
label_kilometer.grid(column=2, row=1, padx=10, pady=10)

# Button at column 1, row 2
button = Button(text="Calculate" , command=calculate_km)
button.grid(column=1, row=2, columnspan=1, pady=10)

window.mainloop()
