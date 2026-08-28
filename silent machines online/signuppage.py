import customtkinter as ct
from PIL import Image, ImageTk
import signinpage
import singuporinbackend
from google.cloud.firestore_v1.client import Client
from detabase import *


def setup_window():
    window = ct.CTk()
    window.geometry("1166x718")
    window.resizable(False, False)
    window.title("silent machines")
    return window


def match_image(window: ct.CTk):
    image_path = "images/2025-Toyota-GR-Supra-001-1080.jpg"
    myimage = Image.open(image_path)
    photo_in_ctk = ImageTk.PhotoImage(myimage)
    bg_start = ct.CTkLabel(window, image=photo_in_ctk, text="")
    bg_start.image = photo_in_ctk
    bg_start.pack(fill="both", expand=True)


def set_frame(window: ct.CTk):
    sframe = ct.CTkFrame(window, width=950, height=600, bg_color="#2E2929")
    sframe.place(anchor="center", relx=0.5, rely=0.5)
    return sframe


def parts_of_frame(sframe: ct.CTkFrame, widow: ct.CTk, db: Client):
    image_path = "images/2025-Morgan-Plus-Six-Pinnacle-003-1080-removebg-preview.png"
    myImage = Image.open(image_path)
    myImage = myImage.resize(size=(500, 281))
    photoBack = ImageTk.PhotoImage(myImage)
    bg_start = ct.CTkLabel(
        sframe, image=photoBack, bg_color="#2E2929", fg_color="#2E2929", text=""
    )
    bg_start.image = photoBack
    bg_start.place(x=5, y=200)

    sign_up_now_font = ("Arial", 35)
    sign_up_font = ("GearedSlab-Bold", 50, "bold")

    ct.CTkLabel(
        sframe,
        text="sign up Now!",
        font=sign_up_now_font,
        fg_color="#205e55",
        bg_color="#2E2929",
    ).place(x=110, y=85)

    ct.CTkLabel(
        sframe,
        text="sign-up",
        font=sign_up_font,
        bg_color="#2E2929",
    ).place(x=600, y=90)
    ct.CTkLabel(
        sframe,
        text="UserName:",
        font=("Arial", 25, "italic"),
        fg_color="#0d595c",
        bg_color="#2E2929",
    ).place(x=550, y=200)
    username_var = ct.StringVar()
    username_entry = ct.CTkEntry(
        sframe,
        textvariable=username_var,
        font=(
            "Arial",
            13,
            "bold",
        ),
        bg_color="#2E2929",
        border_width=False,
        width=250,
        height=35,
        fg_color="black",
    )
    username_entry.place(x=580, y=235)
    ct.CTkLabel(
        sframe,
        text="password:",
        font=("Arial", 25, "italic"),
        fg_color="#0d595c",
        bg_color="#2E2929",
    ).place(x=550, y=330)
    password_var = ct.StringVar()
    password_entery = ct.CTkEntry(
        sframe,
        textvariable=password_var,
        font=(
            "Arial",
            13,
            "bold",
        ),
        bg_color="#2E2929",
        border_width=False,
        width=250,
        height=35,
        fg_color="black",
    )
    password_entery.place(x=580, y=365)
    myImage2 = Image.open("images/UsernameIcon.jpg")
    myImage2 = myImage2.resize(size=(35, 35))
    photoBack2 = ImageTk.PhotoImage(myImage2)
    bg_start2 = ct.CTkLabel(sframe, image=photoBack2, bg_color="#2E2929", text="")
    bg_start2.image = photoBack2  # save photo in app
    bg_start2.place(x=550, y=241)
    ########
    myImage3 = Image.open("images/password_icon.jpg")
    myImage3 = myImage3.resize(size=(32, 32))
    photoBack3 = ImageTk.PhotoImage(myImage3)
    bg_start3 = ct.CTkLabel(sframe, image=photoBack3, bg_color="#2E2929", text="")
    bg_start3.image = photoBack3  # save photo in app
    bg_start3.place(x=550, y=370)
    ct.CTkButton(
        sframe,
        text="Sign Up",
        font=("Arial", 20, "bold"),
        fg_color="#205e55",
        hover_color="#1a4a42",
        bg_color="#2E2929",
        width=200,
        height=50,
        corner_radius=10,
        command=lambda: singuporinbackend.add_user_in_json(
            username_var, password_var, db
        ),
    ).place(x=600, y=450)
    ct.CTkButton(
        sframe,
        text="←",
        font=("Arial", 35),
        bg_color="#2E2929",
        fg_color="#2E2929",
        border_width=0,
        command=lambda: go_to_the_logpage(widow),
    ).place(x=10, y=10)


def go_to_the_logpage(window: ct.CTk):
    window.destroy()
    signinpage.main_log()


def main_sign():
    window = setup_window()
    match_image(window)
    db=IntitialzeDatabase()
    sframe = set_frame(window)
    parts_of_frame(sframe, window, db)
    window.mainloop()



if __name__ == "__main__":
    main_sign()
