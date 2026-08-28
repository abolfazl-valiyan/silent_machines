from customtkinter import CTkButton, CTkLabel, CTkEntry, StringVar
import customtkinter as ct
from PIL import Image as img
from PIL import ImageTk as imgtk
from CTkMessagebox import CTkMessagebox
from tkinter import filedialog
import json
import os
import panel
from global_vars import get_current_user

filename = "users.json"
window = None

def make_json_file():
    if not os.path.exists(filename):
        with open(filename, "w") as myfile:
            json.dump({}, myfile)

def load_users_from_json():
    make_json_file()
    with open(filename, "r") as myfile:
        return json.load(myfile)

def save_users_to_json(users):
    make_json_file()
    with open(filename, "w") as myfile:
        json.dump(users, myfile)

def setup_window():
    global window
    window = ct.CTkToplevel()
    window.geometry("300x500")
    window.resizable(False, False)
    window.title("Silent Machines")
    window.configure()
    return window

def save_password_and_city(username, new_password, new_city):
    users = load_users_from_json()
    if username in users:
        users[username]['password'] = new_password
        users[username]['city'] = new_city
        save_users_to_json(users)
        CTkMessagebox(message="Password and City updated successfully!", icon="check", option_1="ok")

def update_profile_picture(window, username_var):
    file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.png;*.jpg;*.jpeg")])
    if file_path:
        users = load_users_from_json()
        username = username_var.get()
        if username in users:
            users[username]['profile_picture'] = file_path
            save_users_to_json(users)
            display_profile_picture(window, file_path)
            # update_main_panel_profile_picture()

def display_profile_picture(window, file_path):
    myImage = img.open(file_path)
    myImage = myImage.resize((150, 150))
    photoBack = imgtk.PhotoImage(myImage)


    profile_picture_label = CTkButton(
        window, image=photoBack, text="", fg_color="#242424", hover_color="#242424"
    )
    profile_picture_label.image = photoBack 
    profile_picture_label.pack(pady=15)


def image_profile(window, username, password, city):
    users = load_users_from_json()
    file_path = users.get(username, {}).get("profile_picture", r"images/IMG_20241211_012703-removebg-preview.png")
    
    display_profile_picture(window, file_path)
    
    CTkLabel(window, text="Username:").place(anchor="center", relx=0.2, rely=0.3)
    username_var = StringVar(value=username)
    username_entry = CTkEntry(
        window,
        textvariable=username_var,
        font=("Arial", 15, "bold"),
        fg_color="black",
        state="readonly",
    )
    username_entry.place(anchor="center", relx=0.6, rely=0.3)

    CTkLabel(window, text="Password:").place(anchor="center", relx=0.2, rely=0.45)
    password_var = StringVar(value=password)
    password_entry = CTkEntry(
        window,
        textvariable=password_var,
        font=("Arial", 15, "bold"),
        fg_color="black",
    )
    password_entry.place(anchor="center", relx=0.6, rely=0.45)

    CTkLabel(window, text="City:").place(anchor="center", relx=0.2, rely=0.6)
    city_var = StringVar(value=city)
    city_entry = CTkEntry(
        window,
        textvariable=city_var,
        font=("Arial", 15, "bold"),
        fg_color="black",
    )
    city_entry.place(anchor="center", relx=0.6, rely=0.6)

    save_button = CTkButton(
        window, 
        text="Save Password and City", 
        command=lambda: save_password_and_city(username, password_var.get(), city_var.get())
    )
    save_button.place(anchor="center", relx=0.5, rely=0.75)

    upload_button = CTkButton(
        window, 
        text="Change Profile Picture", 
        command=lambda: update_profile_picture(window, username_var)
    )
    upload_button.place(anchor="center", relx=0.5, rely=0.85)

def main_prof():
    username = get_current_user()
    window = setup_window()
    users = load_users_from_json()
    password = users.get(username, {}).get("password", "")
    city = users.get(username, {}).get("city", "")
    image_profile(window, username, password, city)
    window.mainloop()

# def update_main_panel_profile_picture():
#     global window
#     if window:
#         window.destroy()
#         panel.main_panel()  

if __name__ == "__main__":
    main_prof()
