import customtkinter as ct
import json
from CTkMessagebox import CTkMessagebox
from customtkinter import StringVar
from loadingpage import *
import panel
import panelbackend
import os
import paneladmin
from adminLoadingPage import *
import banpanel



import customtkinter as ct
import json
from CTkMessagebox import CTkMessagebox
from customtkinter import StringVar
import os
import panelbackend
from global_vars import set_current_user,get_current_user

filename = "users.json"

def make_json_file():
    if not os.path.exists(filename):
        with open(filename, "w") as myfile:
            json.dump({}, myfile)

def validate_username(username):
    has_letter = any(c.isalpha() for c in username)
    has_number = any(c.isdigit() for c in username)
    return has_letter,has_number

def add_user_in_json(username_var: StringVar, password_var: StringVar, city_var: StringVar):
    make_json_file()
    username = username_var.get()
    password = password_var.get()
    city = city_var.get()

    if not validate_username(username):
        CTkMessagebox(message="Username must contain at least one letter and one number!", icon="warning", option_1="ok")
        return

    if len(password) < 8:
        CTkMessagebox(message="Password must be at least 8 characters long!", icon="warning", option_1="ok")
        return

    if not city:
        CTkMessagebox(message="City cannot be empty!", icon="warning", option_1="ok")
        return

    with open(filename) as myfile:
        result = json.load(myfile)
        if username not in result:
            result[username] = {
                "password": password,
                "cart_items": [],
                "bought_items": [],
                "city": city,
                "ban": False
            }
            with open(filename, "w") as myfile:
                json.dump(result, myfile)
                CTkMessagebox(message=f"{username} successfully added to silent machines! Now going to login.", icon="check", option_1="ok")
        else:
            CTkMessagebox(message="The username and password have already been used!", icon="cancel", option_1="ok")

def login_backend(username_var: StringVar, password_var: StringVar, window: ct.CTk):
    username = username_var.get()
    password = password_var.get()

    with open(filename, "r") as myfile:
        result = json.load(myfile)

    if username == "admin" and password == "1234":
        window.destroy()
        mainAdminLoading()
        paneladmin.main_panel_admin()
    elif username in result and result[username]["ban"] == True:
        window.destroy()
        banpanel.main_ban()
    else:
        if username in result and result[username]['password'] == password:
            panelbackend.current_user = username
            set_current_user(username)
            panelbackend.load_cart_from_json()  
            window.destroy()
            mainLoading()
            panel.main_panel()
        else:
            CTkMessagebox(message="Please check your username or password!", icon="cancel", option_1="ok")

