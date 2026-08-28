import json
import customtkinter as ct
from google.cloud.firestore_v1.client import Client
from datetime import datetime
from CTkMessagebox import CTkMessagebox
import os
from PIL import Image
import panelbackend


def setup_window():
    window = ct.CTk()
    window.geometry("800x600")
    window.resizable(False, False)
    window.title("silent machines")
    return window


def load_users_from_json(filename):
    try:
        with open(filename, "r") as file:
            users = json.load(file)
        return users
    except FileNotFoundError:
        return {}


def show_comments(comment_list_frame: ct.CTkFrame, db: Client, car_id: str):
    for widget in comment_list_frame.winfo_children():
        widget.destroy()

    comments = load_comments_from_firestore(db, car_id)
    for comment in comments:
        frame = ct.CTkFrame(comment_list_frame, corner_radius=10)
        frame.pack(pady=10, padx=10, fill="x")

        ct.CTkLabel(
            frame, text=f"{comment['username']}:", font=("Arial", 12, "bold")
        ).pack(anchor="w")
        ct.CTkLabel(frame, text=comment["comment"], font=("Verdana", 12)).pack(
            anchor="w"
        )
        ct.CTkLabel(frame, text=comment["date"], font=("Arial", 12, "italic")).pack(
            anchor="w"
        )


def save_comment_to_json(car_id, username, comment_text):
    if os.path.exists("comments.json"):
        with open("comments.json", "r") as file:
            comments_data = json.load(file)
    else:
        comments_data = {}

    if car_id not in comments_data:
        comments_data[car_id] = []

    comments_data[car_id].append(
        {
            "username": username,
            "comment": comment_text,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
    )

    with open("comments.json", "w") as file:
        json.dump(comments_data, file, indent=4)


def upload_comment_to_firestore(car_id, username, comment_text, db: Client):
    try:
        comment = {
            "username": username,
            "comment": comment_text,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
        car_doc = db.collection("comments").document(car_id)
        car_doc_data = car_doc.get().to_dict() or {}
        existing_comments = car_doc_data.get("comments", [])
        existing_comments.append(comment)
        car_doc.set({"comments": existing_comments}, merge=True)
        CTkMessagebox(
            message="Comment uploaded successfully!", icon="check", option_1="ok"
        )
    except Exception as e:
        CTkMessagebox(
            message=f"Failed to upload comment to Firestore: {str(e)}",
            icon="warning",
            option_1="ok",
        )


def load_comments_from_firestore(db: Client, car_id):
    try:
        car_doc = db.collection("comments").document(car_id).get()
        if car_doc.exists:
            return car_doc.to_dict().get("comments", [])
        else:
            return []
    except Exception as e:
        CTkMessagebox(
            message=f"Failed to load comments: {str(e)}", icon="warning", option_1="ok"
        )
        return []


def submit_comment(car_id, comment_text, db: Client, comment_list_frame):
    username = panelbackend.current_user
    if not comment_text:
        CTkMessagebox(message="Comment cannot be empty!", icon="warning", option_1="ok")
        return

    save_comment_to_json(car_id, username, comment_text)
    upload_comment_to_firestore(car_id, username, comment_text, db)

    show_comments(comment_list_frame, db, car_id)


def comment_window(car_id, db: Client):
    username = panelbackend.current_user
    window = setup_window()

    main_frame = ct.CTkFrame(window)
    main_frame.pack(fill="both", expand=True, padx=10, pady=10)

    comment_list_frame = ct.CTkScrollableFrame(main_frame)
    comment_list_frame.pack(fill="both", expand=True)

    comment_input_frame = ct.CTkFrame(main_frame)
    comment_input_frame.pack(fill="x", pady=10)

    comment_entry = ct.CTkEntry(
        comment_input_frame, placeholder_text="Enter your comment", width=600
    )
    comment_entry.pack(side="left", padx=10)

    submit_button = ct.CTkButton(
        comment_input_frame,
        fg_color="#1c0207",
        font=("Arial", 25, "bold"),
        text="➢",
        command=lambda: submit_comment(
            car_id, comment_entry.get(), db, comment_list_frame
        ),
    )
    submit_button.pack(side="left")

    show_comments(comment_list_frame, db, car_id)

    window.mainloop()
