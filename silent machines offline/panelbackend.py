
import json
import os
from CTkMessagebox import CTkMessagebox
from customtkinter import StringVar
from win10toast import ToastNotifier

current_user = None  

def set_current_user(username):
    global current_user
    current_user = username  

def get_current_user():
    return current_user  

cart_items = []
bought_items = []


def make_json_file():
    if not os.path.exists("users.json"):
        with open("users.json", "w") as myfile:
            json.dump({}, myfile)

def save_cart_to_json():
    global cart_items, bought_items 
    current_user = get_current_user()
    if current_user is None:
        return
    try:
        with open("users.json", "r") as myfile:
            result = json.load(myfile)
    except FileNotFoundError:
        result = {} 

    if current_user in result:
        result[current_user]["cart_items"] = cart_items
        result[current_user]["bought_items"] = bought_items

    with open("users.json", "w") as myfile:
        json.dump(result, myfile, indent=4)  

def load_cart_from_json():
    global cart_items, bought_items 
    current_user = get_current_user()
    if current_user is None:
        return
    try:
        with open("users.json", "r") as myfile:
            result = json.load(myfile)
        if current_user in result:
            cart_items = result[current_user].get("cart_items", [])
            bought_items = result[current_user].get("bought_items", [])
    except FileNotFoundError:
        cart_items = []
        bought_items = []

def add_to_cart(item):
    cart_items.append(item)  
    save_cart_to_json()  

def buy_item(item):
    if item in cart_items:
        bought_items.append(item)
        cart_items.remove(item)
        save_cart_to_json() 
        toast = ToastNotifier()
        toast.show_toast(
            "Silent Machines",
            f"You have successfully purchased:{item["name"]}",
            duration=20,
            icon_path="icon.ico",
            threaded=True,
        )
