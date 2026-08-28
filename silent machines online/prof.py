
from PIL import Image, ImageTk
from customtkinter import CTkButton, StringVar
import customtkinter as ct
from profback import load_users_from_json


def setup_window():
    window = ct.CTkToplevel()
    window.geometry("300x500")
    window.resizable(False, False)
    window.title("Silent Machines")
    window.configure()
    return window

def image_profile(window, username, password):
    image_path = "images/IMG_20241211_012703-removebg-preview.png"
    try:
        my_image = Image.open(image_path).resize((150, 150))
    except FileNotFoundError:
        print(f"Image file not found: {image_path}")
        return

    ctk_image = ct.CTkImage(dark_image=my_image, light_image=my_image, size=(150, 150))

    bg_start = CTkButton(
        window, image=ctk_image, text="", fg_color="#242424", hover_color="#242424"
    )
    bg_start.pack(pady=15)

    ct.CTkLabel(window, text="Username:").place(anchor="center", relx=0.2, rely=0.4)
    username_var = StringVar(value=username)
    username_entry = ct.CTkEntry(
        window,
        textvariable=username_var,
        font=("Arial", 15, "bold"),
        fg_color="black",
        state="readonly"  # این گزینه برای فقط خواندنی کردن ورودی
    )
    username_entry.place(anchor="center", relx=0.6, rely=0.4)

    ct.CTkLabel(window, text="Password:").place(anchor="center", relx=0.2, rely=0.55)
    password_var = StringVar(value=password)
    password_entry = ct.CTkEntry(
        window,
        textvariable=password_var,
        font=("Arial", 15, "bold"),
        fg_color="black",
        state="readonly"  # این گزینه برای فقط خواندنی کردن ورودی
    )
    password_entry.place(anchor="center", relx=0.6, rely=0.55)


def main_prof(username):
    window = setup_window()
    users = load_users_from_json()
    password = users.get(username, {}).get("password", "") 
    image_profile(window, username, password)
    window.mainloop()


if __name__ == "__main__":
    current_user = "user1"  
    main_prof(current_user)
