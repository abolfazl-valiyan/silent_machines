import json
import os
from CTkMessagebox import CTkMessagebox
from customtkinter import StringVar
import customtkinter as ct
from google.cloud.firestore_v1.client import Client

current_user = None
cart_items = []
bought_items = []
filename = "users.json"

def make_json_file():
    if not os.path.exists(filename):
        with open(filename, "w") as myfile:
            json.dump({}, myfile)

def save_cart_to_json():
    with open(filename, "r") as myfile:
        result = json.load(myfile)
    if current_user in result:
        result[current_user]["cart_items"] = cart_items
        result[current_user]["bought_items"] = bought_items
    with open(filename, "w") as myfile:
        json.dump(result, myfile)

def load_cart_from_json():
    global cart_items, bought_items
    with open(filename, "r") as myfile:
        result = json.load(myfile)
    if current_user in result:
        cart_items = result[current_user].get("cart_items", [])
        bought_items = result[current_user].get("bought_items", [])

def save_cart_to_db(db: Client):
    user_doc_ref = db.collection("users").document(current_user)
    user_data = {
        "cart_items": cart_items,
        "bought_items": bought_items
    }
    
    user_doc_ref.set(user_data, merge=True)

def load_cart_from_db(db: Client):
    global cart_items, bought_items
    user_doc_ref = db.collection("users").document(current_user)
    doc = user_doc_ref.get()
    if doc.exists:
        user_data = doc.to_dict()
        cart_items = user_data.get("cart_items", [])
        bought_items = user_data.get("bought_items", [])

def buy_item(item, db: Client):
    bought_items.append(item)
    cart_items.remove(item)
    save_cart_to_db(db)
    CTkMessagebox(
        message="You have successfully purchased the machine",
        icon="check",
        option_1="ok",
    )
