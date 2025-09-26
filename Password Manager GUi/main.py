from tkinter import *
from tkinter import messagebox
import random
from random import choice, shuffle
import pyperclip
# ---------------------------- PASSWORD GENERATOR ------------------------------- #

# This code generates a random password with a mix of letters, numbers, and symbols.

def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
            'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    # The password will be generated with a mix of letters, numbers, and symbols.

    # Randomly decide how many of each to include
    nr_letters = random.randint(4, 6)   # between 4–8 letters
    nr_symbols = random.randint(2, 4)   # between 2–4 symbols
    nr_numbers = random.randint(2, 4)   # between 2–4 numbers

    # Hard level password generation
    password_list = []

    for _ in range(nr_letters):
        password_list.append(random.choice(letters))
    for _ in range(nr_symbols):
        password_list.append(random.choice(symbols))
    for _ in range(nr_numbers):
        password_list.append(random.choice(numbers))

    random.shuffle(password_list)

    # Convert list to string
    # password_generated is a string that contains the generated password.
    password_generated = "".join(password_list)
    password.insert(0, password_generated)
    pyperclip.copy(password_generated)  # Copy the generated password to clipboard
    messagebox.showinfo(title="Password Manager", message=f"Your password has been copied to clipboard:\n{password_generated}\nYou can paste it in the password field.")
    # Show a message box with the generated password and copy it to clipboard for easy pasting.
    
    


# ---------------------------- SAVE PASSWORD ------------------------------- #
# First create a function to save the website, email and the password
# then create a file called data.txt to store the information and each time the user clicks the "Add" button, the information will be saved in that file.
# after the data is saved, clear the input fields for the next entry.
def save():
    website_info = website.get()
    email_info = email.get()
    password_info = password.get()

    if  len(website_info) == 0 or len(password_info) == 0:
        messagebox.showerror(title="Error", message="Please make sure you haven't left any fields empty.")
    else:    
        is_ok = messagebox.askyesnocancel(title="Password Manager", message=f"These are the details entered:\nWebsite: {website_info}\nEmail: {email_info}\nPassword: {password_info}\nIs it ok to save?")
        # if the user clicks "yes", save the data in the file, if "no", do nothing, and if "cancel", close the window.
        # if the user clicks "yes", save the data in the file, if "no", do nothing, and if "cancel", close the window.
        
        if is_ok:
            with open("data.txt" , "a") as data_file:
                data_file.write(f"{website_info} | {email_info} | {password_info}\n")
                messagebox.showinfo(title= "Password Manager", message="Your data has been saved successfully!")
            website.delete(0 , END)
            password.delete(0 , END)
            website.focus()
# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=50 , pady=50)
canvas = Canvas(width=200 , height=200)
logo_img = PhotoImage(file="logo.png")
canvas.create_image(100 , 100 , image = logo_img)
canvas.grid(row=0, column=1)

website_label = Label(text="Website:")
website = Entry(width=35)
website.focus()
website_label.grid(row=1, column=0)
website.grid(row=1, column=1, columnspan=2)

Email_label = Label(text="Email/Username:")
Email_label.grid(row=2, column=0)
email = Entry(width=35)
email.insert(0, "suvssextras@gmail.com")
email.grid(row=2, column=1, columnspan=2)

password_label = Label(text="Password:")
password_label.grid(row=3, column=0)
password = Entry(width=21)
password.grid(row=3, column=1)

generate_password = Button(text="Generate Password", width=15 , command=generate_password)
generate_password.grid(row=3, column=2)

add = Button(text="Add", width=36 , command=save)
add.grid(row=4, column=1, columnspan=2)




window.mainloop()