# import json
# import customtkinter as ct
# from google.cloud.firestore_v1.client import Client
# from datetime import datetime
# from CTkMessagebox import CTkMessagebox
# import os
# from PIL import Image

# # -------------------- بارگذاری اطلاعات کاربران --------------------
# def load_users_from_json(filename):
#     try:
#         with open(filename, "r") as file:
#             users = json.load(file)
#         return users
#     except FileNotFoundError:
#         return {}

# # -------------------- فرآیند لاگین --------------------
# def login(username, password):
#     users = load_users_from_json("users.json")

#     if username in users:
#         if users[username]["password"] == password:
#             return username  # برمی‌گرداند نام کاربری
#         else:
#             CTkMessagebox(message="Incorrect password!", icon="warning", option_1="ok")
#             return None
#     else:
#         CTkMessagebox(message="Username not found!", icon="warning", option_1="ok")
#         return None

# # -------------------- نمایش کامنت‌ها --------------------
# def show_comments(comment_list_frame: ct.CTkFrame, db: Client, car_id: str):
#     # پاکسازی کامنت‌های قبلی
#     for widget in comment_list_frame.winfo_children():
#         widget.destroy()

#     comments = load_comments_from_firestore(db, car_id)
#     for comment in comments:
#         frame = ct.CTkFrame(comment_list_frame, corner_radius=10)
#         frame.pack(pady=10, padx=10, fill="x")

#         ct.CTkLabel(frame, text=f"{comment['username']}:", font=("Arial", 12, "bold")).pack(anchor="w")
#         ct.CTkLabel(frame, text=comment["comment"], font=("Arial", 12)).pack(anchor="w")

# # -------------------- ذخیره و ارسال کامنت‌ها --------------------
# def save_comment_to_json(car_id, username, comment_text):
#     if os.path.exists('comments.json'):
#         with open('comments.json', 'r') as file:
#             comments_data = json.load(file)
#     else:
#         comments_data = {}

#     if car_id not in comments_data:
#         comments_data[car_id] = []

#     comments_data[car_id].append({
#         "username": username,
#         "comment": comment_text,
#         "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#     })

#     with open('comments.json', 'w') as file:
#         json.dump(comments_data, file, indent=4)

# def upload_comment_to_firestore(car_id, username, comment_text, db: Client):
#     try:
#         comment = {
#             "car_id": car_id,
#             "username": username,
#             "comment": comment_text,
#             "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#         }
#         db.collection("comments").add(comment)
#         CTkMessagebox(message="Comment uploaded successfully!", icon="check", option_1="ok")
#     except Exception as e:
#         CTkMessagebox(message=f"Failed to upload comment to Firestore: {str(e)}", icon="warning", option_1="ok")

# def load_comments_from_firestore(db: Client, car_id):
#     try:
#         comments_ref = db.collection("comments").where("car_id", "==", car_id)
#         comments = comments_ref.stream()
#         return [comment.to_dict() for comment in comments]
#     except Exception as e:
#         CTkMessagebox(message=f"Failed to load comments: {str(e)}", icon="warning", option_1="ok")
#         return []

# # -------------------- ارسال کامنت --------------------
# def submit_comment(car_id, username, comment_text, db: Client, comment_list_frame):
#     if not comment_text:
#         CTkMessagebox(message="Comment cannot be empty!", icon="warning", option_1="ok")
#         return

#     save_comment_to_json(car_id, username, comment_text)
#     upload_comment_to_firestore(car_id, username, comment_text, db)

#     show_comments(comment_list_frame, db, car_id)

# # -------------------- پنجره کامنت‌ها --------------------
# def comment_window(car_id, logged_in_user, db: Client):
#     window = setup_window()

#     main_frame = ct.CTkFrame(window)
#     main_frame.pack(fill="both", expand=True, padx=10, pady=10)

#     comment_list_frame = ct.CTkFrame(main_frame)
#     comment_list_frame.pack(fill="both", expand=True)

#     comment_input_frame = ct.CTkFrame(main_frame)
#     comment_input_frame.pack(fill="x", pady=10)

#     comment_entry = ct.CTkEntry(comment_input_frame, placeholder_text="Enter your comment", width=600)
#     comment_entry.pack(side="left", padx=10)

#     submit_button = ct.CTkButton(
#         comment_input_frame,
#         text="Submit",
#         command=lambda: submit_comment(car_id, logged_in_user, comment_entry.get(), db, comment_list_frame),
#     )
#     submit_button.pack(side="left")

#     show_comments(comment_list_frame, db, car_id)

#     window.mainloop()

# # -------------------- پنجره ورود --------------------
# def login_window(db: Client):
#     def attempt_login():
#         username = username_entry.get()
#         password = password_entry.get()

#         logged_in_user = login(username, password)  # احراز هویت کاربر
#         if logged_in_user:
#             comment_window("car_id_example", logged_in_user, db)  # پس از ورود موفق وارد صفحه کامنت‌ها می‌شود

#     login_win = ct.CTk()
#     login_win.geometry("400x300")
#     login_win.title("Login")

#     frame = ct.CTkFrame(login_win)
#     frame.pack(pady=50, padx=50)

#     username_label = ct.CTkLabel(frame, text="Username")
#     username_label.grid(row=0, column=0, pady=5)

#     username_entry = ct.CTkEntry(frame, placeholder_text="Enter username")
#     username_entry.grid(row=0, column=1, pady=5)

#     password_label = ct.CTkLabel(frame, text="Password")
#     password_label.grid(row=1, column=0, pady=5)

#     password_entry = ct.CTkEntry(frame, show="*", placeholder_text="Enter password")
#     password_entry.grid(row=1, column=1, pady=5)

#     login_button = ct.CTkButton(frame, text="Login", command=attempt_login)
#     login_button.grid(row=2, columnspan=2, pady=20)

#     login_win.mainloop()

# # -------------------- پنجره اصلی --------------------
# def setup_window():
#     window = ct.CTk()
#     window.geometry("800x600")
#     window.resizable(False, False)
#     window.title("Comments")
#     return window
import random
from tkinter import Tk, Label, Button, StringVar, Radiobutton
from arabic_reshaper import reshape
from bidi.algorithm import get_display

def format_persian_text(text):
    reshaped_text = reshape(text)
    return get_display(reshaped_text)

def gol_ya_pooch_gui():
    def check_guess():
        user_guess = selected_hand.get()
        if user_guess == "":
            result_var.set(format_persian_text("لطفاً یک گزینه را انتخاب کنید."))
            return

        if user_guess == hand_with_flower:
            result_var.set(format_persian_text(f"تبریک! گل در دست {user_guess} بود."))
        else:
            result_var.set(format_persian_text(f"اشتباه! گل در دست {hand_with_flower} بود."))

    def reset_game():
        nonlocal hand_with_flower
        hand_with_flower = random.choice(["چپ", "راست"])
        selected_hand.set("")
        result_var.set(format_persian_text("گل در کدام دست است؟"))

    # انتخاب تصادفی دست
    hand_with_flower = random.choice(["چپ", "راست"])

    # تنظیمات پنجره اصلی
    root = Tk()
    root.title(format_persian_text("بازی گل یا پوچ"))
    root.geometry("400x300")

    # متغیرها
    selected_hand = StringVar(value="")
    result_var = StringVar(value=format_persian_text("گل در کدام دست است؟"))

    # برچسب نتیجه
    result_label = Label(root, textvariable=result_var, font=("Arial", 14), wraplength=350)
    result_label.pack(pady=20)

    # گزینه‌های دست چپ و راست
    Radiobutton(root, text=format_persian_text("چپ"), variable=selected_hand, value="چپ", font=("Arial", 12)).pack(anchor="w", padx=20)
    Radiobutton(root, text=format_persian_text("راست"), variable=selected_hand, value="راست", font=("Arial", 12)).pack(anchor="w", padx=20)

    # دکمه بررسی
    check_button = Button(root, text=format_persian_text("بررسی"), command=check_guess, font=("Arial", 12), bg="#4CAF50", fg="white")
    check_button.pack(pady=10)

    # دکمه شروع مجدد
    reset_button = Button(root, text=format_persian_text("شروع مجدد"), command=reset_game, font=("Arial", 12), bg="#f44336", fg="white")
    reset_button.pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    gol_ya_pooch_gui()
