import customtkinter as ct
from PIL import Image
import json
from tkinter import filedialog
import panelbackend

filename = "cars.json"



def save_cars_to_json(cars, filename):
    with open(filename, "w") as file:
        json.dump(cars, file, indent=4)



def load_cars_from_json(filename):
    try:
        with open(filename, "r") as file:
            cars = json.load(file)
        return cars
    except FileNotFoundError:
        return []


cars = load_cars_from_json(filename)


def see_cars(right_fr: ct.CTkFrame):
    for widget in right_fr.winfo_children():
        widget.destroy()

    for car in cars:
        frame = ct.CTkFrame(right_fr, corner_radius=10)
        frame.pack(pady=10, padx=10, fill="x")

        img = Image.open(car["image"])
        img = img.resize((100, 100))
        photo = ct.CTkImage(dark_image=img, size=(100, 100))

        img_label = ct.CTkLabel(frame, image=photo, text="")
        img_label.pack(side="left", padx=10)

        info_frame = ct.CTkFrame(frame)
        info_frame.pack(side="left", fill="x", expand=True)

        name_label = ct.CTkLabel(
            info_frame, text=car["name"], font=("Verdana", 15, "bold")
        )
        name_label.pack(anchor="w", pady=5)

        price_label = ct.CTkLabel(info_frame, text=car["price"], font=("Verdana", 12))
        price_label.pack(anchor="w", pady=5)

        add_button = ct.CTkButton(
            info_frame,
            text="Add to cart",
            fg_color="#2a2340",
            hover_color="#0e042e",
            command=lambda car=car: add_to_cart(car, right_fr),
        )
        add_button.pack(anchor="w", pady=5)

        comment_button = ct.CTkButton(
            info_frame, text="Comment", fg_color="#61070d", hover_color="#0e042e"
        )
        comment_button.pack(anchor="w", pady=5)


def add_to_cart(car, right_fr):
    panelbackend.cart_items.append(car)
    panelbackend.save_cart_to_json()
    show_cart(right_fr)


def show_cart(right_fr: ct.CTkFrame):
    for widget in right_fr.winfo_children():
        widget.destroy()

    for item in panelbackend.cart_items:
        frame = ct.CTkFrame(right_fr, corner_radius=10)
        frame.pack(pady=10, padx=10, fill="x")

        img = Image.open(item["image"])
        img = img.resize((100, 100))
        photo = ct.CTkImage(dark_image=img, size=(100, 100))

        img_label = ct.CTkLabel(frame, image=photo, text="")
        img_label.pack(side="left", padx=10)

        info_frame = ct.CTkFrame(frame)
        info_frame.pack(side="left", fill="x", expand=True)

        name_label = ct.CTkLabel(
            info_frame, text=item["name"], font=("Verdana", 15, "bold")
        )
        name_label.pack(anchor="w", pady=5)

        price_label = ct.CTkLabel(info_frame, text=item["price"], font=("Verdana", 12))
        price_label.pack(anchor="w", pady=5)

        buy_button = ct.CTkButton(
            info_frame,
            text="Buy",
            fg_color="#009688",
            hover_color="#00796B",
            command=lambda item=item: buy_item(item, right_fr),
        )
        buy_button.pack(anchor="w", pady=5)

        remove_button = ct.CTkButton(
            info_frame,
            text="Remove",
            fg_color="#631f1f",
            hover_color="#00796B",
            command=lambda item=item: remove_item(item, right_fr),
        )
        remove_button.pack(anchor="w", pady=5)


def buy_item(item, right_fr):
    panelbackend.buy_item(item)
    show_cart(right_fr)


def remove_item(item, right_fr):
    panelbackend.cart_items.remove(item)
    panelbackend.save_cart_to_json()
    show_cart(right_fr)


def show_bought_items(right_fr: ct.CTkFrame):
    for widget in right_fr.winfo_children():
        widget.destroy()

    for item in panelbackend.bought_items:
        frame = ct.CTkFrame(right_fr, corner_radius=10)
        frame.pack(pady=10, padx=10, fill="x")

        img = Image.open(item["image"])
        img = img.resize((100, 100))
        photo = ct.CTkImage(dark_image=img, size=(100, 100))

        img_label = ct.CTkLabel(frame, image=photo, text="")
        img_label.pack(side="left", padx=10)

        info_frame = ct.CTkFrame(frame)
        info_frame.pack(side="left", fill="x", expand=True)

        name_label = ct.CTkLabel(
            info_frame, text=item["name"], font=("Verdana", 15, "bold")
        )
        name_label.pack(anchor="w", pady=5)

        price_label = ct.CTkLabel(info_frame, text=item["price"], font=("Verdana", 12))
        price_label.pack(anchor="w", pady=5)


def exit(window: ct.CTk):
    panelbackend.save_cart_to_json()
    window.destroy()
