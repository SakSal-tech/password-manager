from tkinter import *
from tkinter import messagebox
import random
import pyperclip  # used for copying text to clip board
import json

#from PasswordGenerator import randomPassword

# ---------------------------- PASSWORD GENERATOR ------------------------------- #

# ---------------------------- SAVE PASSWORD ------------------------------
# ---------------------------- UI SETUP ------------------------------- #

window = Tk()  # creating a window
window.title("Password Manager")  # give a title

window.config(bg="lightpink", padx=50, pady=50)
canvas = Canvas(bg="blue", height=200, width=200)  # canvas widget
logo_img = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=logo_img)  # x and y position
canvas.grid(row=0, column=1)
#canvas.pack()
web_label = Label(text="Website: ")
grid = web_label.grid(row=1, column=0)
username_label = Label(text="Email: ")
username_label.grid(row=2, column=0)

pass_label = Label(text="Password")
pass_label.grid(row=3, column=0)

web_text = Entry(width=35)
web_text.grid(row=1, column=1, columnspan=2)
web_text.focus()
user_text = Entry(width=35)
user_text.grid(row=2, column=1, columnspan=2)
user_text.insert(2, "saksalad@gmail.com")
pass_text = Entry(width=21)
pass_text.grid(row=3, column=1)


def randomPassword():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
               'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
               'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    password_list = []

    for char in range(nr_letters):
        password_list.append(random.choice(letters))

    pass

    for char in range(nr_symbols):
        password_list += random.choice(symbols)

    for char in range(nr_numbers):
        password_list += random.choice(numbers)

    random.shuffle(password_list)

    password = ""
    for char in password_list:
        password += char
    pass_text.insert(0, password)
    pyperclip.copy(password)  # copy it to clipboard

    return password


def Add():
    website = web_text.get()
    email = user_text.get()
    password = pass_text.get()
    new_data = {website: {"email": email,
                          "password": password}}
    #user_file =open("Users.txt","a")
    # user_file.writelines(web_text.get() + "\n")
    # user_file.write(user_text.get()+ "\n")
    # user_file.write(pass_text.get())
    if len(website) < 1 or len(password) < 1:
        messagebox.showerror("Missing Information", "Either website or password are left blank, please check and fill")
    else:
        try:
            with open("Users.json", "r") as user_file:
                # to read from the jason file
                data = json.load(user_file)
        # if this fails we can catch the error
        except FileNotFoundError:
            with open("Users.json", "w") as user_file:
                # dump means save, new_data is the dictionary to insert data and then uer_file is the variable holding data
                json.dump(new_data, user_file, indent=4)
                 #print(data)
        # code in the else block is executed only if everything in the try block succeeds
        else:
            # Updating old data we got hold in the load function above with new data
            data.update(new_data)
            with open("Users.json", "w") as user_file:
                # dump means save, dump the updated daa is the dictionary to insert data and then uer_file is the variable holding data
                json.dump(data, user_file, indent=4)
                 #print(data)
        # code will execute if the try fails or not. No matter it will execute
        finally:
                web_text.delete(0, END)
                pass_text.delete(0, 'end')  # END or end
def Search():
    pass

button = Button(text="Generate Password: ", command=randomPassword)
button.grid(row=3, column=2)

add_button = Button(text="Add", width=36, command=Add)
add_button.grid(row=4, column=1, columnspan=2)


#b = Label(bg="blue", width=40, height=5)
#b.grid(row=2, column=0, columnspan=2)  # columnspan means how many columns this will stretch

window.mainloop()
#Password Generator Project
