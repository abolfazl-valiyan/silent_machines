import customtkinter as ct
import json
from tkinter import filedialog
from PIL import Image, ImageTk
from CTkMessagebox import CTkMessagebox
from paneladminbackend import *

filename = "users.json"
cars = load_cars_from_json("cars.json")


def save_machine(car_name_entry, car_price_entry, car_image_path):
    car_name = car_name_entry.get()
    car_price = car_price_entry.get()
    car_image = car_image_path.get()

    if not car_name or not car_price or not car_image:
        CTkMessagebox(message="Please fill all fields!", icon="warning")
    else:
        cars = load_cars_from_json("cars.json")
        cars.append({"name": car_name, "price": car_price, "image": car_image})
        save_cars_to_json(cars, "cars.json")

        CTkMessagebox(message="Machine added successfully!", icon="info")


def add_machine_form(right_fr: ct.CTkFrame):
    for widget in right_fr.winfo_children():
        widget.destroy()

    form_title = ct.CTkLabel(
        right_fr, text="Add New Car Machine", font=("Arial", 18, "bold")
    )
    form_title.pack(pady=20)

    car_name_label = ct.CTkLabel(right_fr, text="Car Name:")
    car_name_label.pack(pady=(0, 5))
    car_name_entry = ct.CTkEntry(right_fr, placeholder_text="Enter car name")
    car_name_entry.pack(pady=5, padx=20, fill="x")

    car_price_label = ct.CTkLabel(right_fr, text="Car Price:")
    car_price_label.pack(pady=(10, 5))
    car_price_entry = ct.CTkEntry(right_fr, placeholder_text="Enter car price")
    car_price_entry.pack(pady=5, padx=20, fill="x")

    car_image_path = ct.StringVar()

    car_image_label = ct.CTkLabel(right_fr, text="Car Image:")
    car_image_label.pack(pady=(10, 5))

    ct.CTkButton(
        right_fr,
        fg_color="#f50a39",
        hover_color="#3d010d",
        text="Select Image",
        command=lambda: select_image(car_image_path),
    ).pack(pady=5)

    car_image_entry = ct.CTkEntry(
        right_fr,
        textvariable=car_image_path,
        state="readonly",
        placeholder_text="No image selected",
    )
    car_image_entry.pack(pady=5, padx=20, fill="x")

    save_button = ct.CTkButton(
        right_fr,
        text="Save Machine",
        command=lambda: save_machine(car_name_entry, car_price_entry, car_image_path),
        fg_color="#73454e",
        hover_color="#705258",
        font=("Arial", 14, "bold"),
        height=50,
    )
    save_button.pack(pady=100)


def select_image(car_image_path):
    filetypes = (
        ("PNG files", "*.png"),
        ("JPG files", "*.jpg"),
        ("JPEG files", "*.jpeg"),
    )

    filepath = filedialog.askopenfilename(filetypes=filetypes)

    if filepath:
        car_image_path.set(filepath)
        CTkMessagebox(message="Image selected successfully!", icon="info")
    else:
        CTkMessagebox(message="No image selected.", icon="warning")


def see_users(right_fr: ct.CTkFrame):
    for widget in right_fr.winfo_children():
        widget.destroy()

    users = load_users_from_json(filename)
    for username in users:
        frame = ct.CTkFrame(right_fr, corner_radius=10)
        frame.pack(pady=10, padx=10, fill="x")

        username_label = ct.CTkLabel(frame, text=username, font=("Verdana", 15, "bold"))
        username_label.pack(side="left", padx=10)

        btn_frame = ct.CTkFrame(frame)
        btn_frame.pack(side="right")

        def create_toggle_ban_button(username, users):
            is_banned = users[username].get("ban", False)
            ban_button = ct.CTkButton(
                btn_frame,
                text="Unban" if is_banned else "Ban",
                fg_color="#7a050f" if not is_banned else "#2ecc71",
                hover_color="#b50514" if not is_banned else "#27ae60",
                command=lambda: toggle_ban(username, ban_button)
            )
            return ban_button

        ban_button = create_toggle_ban_button(username, users)
        ban_button.pack(side="right", padx=5)

        remove_button = ct.CTkButton(
            btn_frame,
            text="Delete",
            fg_color="#E74C3C",
            hover_color="#C0392B",
            command=lambda username=username, frame=frame: delete_user(username, frame),
        )
        remove_button.pack(side="right", padx=5)

def exit(window:ct.CTk):
    window.destroy()
    