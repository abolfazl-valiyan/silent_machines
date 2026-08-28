import json
from CTkMessagebox import CTkMessagebox
from detabase import *
from google.cloud.firestore_v1.client import Client
db=IntitialzeDatabase()

filename = "users.json"


def load_cars_from_json(filepath):
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_cars_to_json(cars, filepath):
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(cars, file, ensure_ascii=False, indent=4)


def load_users_from_json(filepath):
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_users_to_json(users, filepath):
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(users, file, ensure_ascii=False, indent=4)

filename_users = "users.json"

def delete_user(username, frame):
    users = load_users_from_json(filename_users)
    if username in users:
        del users[username]
        save_users_to_json(users, filename_users)
        CTkMessagebox(message=f"User {username} deleted successfully!", icon="info")
        frame.destroy()
    else:
        CTkMessagebox(message=f"{username} no deleted", icon="warning")


def toggle_ban(username, btn):
    users = load_users_from_json(filename)

    if username in users:
        is_banned = users[username].get("ban", False)
        users[username]["ban"] = not is_banned
        save_users_to_json(users, filename)


        db.collection("users").document(username).update({
            "ban": users[username]["ban"]
        })

        btn.configure(
            text="Unban" if users[username]["ban"] else "Ban",
            fg_color="#7a050f" if not users[username]["ban"] else "#2ecc71",
            hover_color="#b50514" if not users[username]["ban"] else "#27ae60"
        )

        CTkMessagebox(
            message=f"User {username} {'banned' if users[username]['ban'] else 'unbanned'} successfully!",
            icon="info"
        )
    else:
        CTkMessagebox(message=f"User {username} not found.", icon="warning")
