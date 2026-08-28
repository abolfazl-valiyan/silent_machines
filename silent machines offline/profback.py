import json
from CTkMessagebox import CTkMessagebox

def load_users_from_json():
    try:
        with open("users.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}
