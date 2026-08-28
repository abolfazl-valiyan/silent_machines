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
from google.cloud.firestore_v1.client import Client
from google.api_core.exceptions import PermissionDenied
filename = "users.json"


def make_json_file():
    if not os.path.exists(filename):
        with open(filename, "w") as myfile:
            json.dump({}, myfile)


def validate_username(username):
    has_letter = any(c.isalpha() for c in username)
    has_number = any(c.isdigit() for c in username)
    return has_letter , has_number


def add_user_in_json(username_var: StringVar, password_var: StringVar, db: Client):
    make_json_file()
    username = username_var.get()
    password = password_var.get()

    if not validate_username(username):
        CTkMessagebox(
            message="Username must contain at least one letter and one number!",
            icon="warning",
            option_1="ok",
        )
        return

    if len(password) < 8:
        CTkMessagebox(
            message="Password must be at least 8 characters long!",
            icon="warning",
            option_1="ok",
        )
        return

    with open(filename) as myfile:
        result = json.load(myfile)
        if username not in result:
            result[username] = {
                "password": password,
                "cart_items": [],
                "bought_items": [],
                "ban": False,
            }
            with open(filename, "w") as myfile:
                json.dump(result, myfile)
                CTkMessagebox(
                    message=f"{username} successfully added to silent machines! Now going to login.",
                    icon="check",
                    option_1="ok",
                )
            add_to_database(db, username, result[username])  
        else:
            CTkMessagebox(
                message="The username and password have already been used!",
                icon="cancel",
                option_1="ok",
            )


def login_backend(username_var: StringVar, password_var: StringVar, window: ct.CTk, db: Client):
    username = username_var.get()
    password = password_var.get()
    try:
        check_user_in_db(db, username, password, window)
    except PermissionDenied:
        CTkMessagebox(
            title="Error 403",
            message="please check your internet",
            icon="cancel",
        )


def add_to_database(db: Client, username: str, data: dict):
    db.collection("users").document(username).set(data)


def check_user_in_db(db: Client, username: str, password: str, window: ct.CTk):
    user_doc = db.collection("users").document(username)
    doc_object = user_doc.get()

    if doc_object.exists:
        user_data = doc_object.to_dict()
        
        if user_data.get("ban", False):
            window.destroy()
            banpanel.main_ban()
        elif user_data.get("password") == password:
            if username == "admin" and password=="1234":
                window.destroy()
                mainAdminLoading()
                paneladmin.main_panel_admin()
            else:
                panelbackend.current_user = username
                panelbackend.load_cart_from_db(db)
                window.destroy()
                mainLoading()
                panel.main_panel()
        else:
            CTkMessagebox(
                title="Error",
                message="Incorrect password. Please try again.",
                icon="cancel",
            )
    else:
        CTkMessagebox(
            title="Error",
            message="User does not exist. Please check your username.",
            icon="cancel",
        )
