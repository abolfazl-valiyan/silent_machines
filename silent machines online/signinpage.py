import customtkinter as ct
from PIL import Image, ImageTk
import signuppage
import singuporinbackend
from detabase import *
from google.cloud.firestore_v1.client import Client



def setup_window():
    window = ct.CTk()
    window.geometry("1166x718")
    window.resizable(False, False)
    window.title("silent machines")
    return window


def match_image(window: ct.CTk):
    image_path = "images/2024-Jaguar-Type-00-Concept-001-1080.jpg"
    myimage = Image.open(image_path)
    photo_in_ctk = ImageTk.PhotoImage(myimage)
    bg_start = ct.CTkLabel(window, image=photo_in_ctk, text="")
    bg_start.image = photo_in_ctk
    bg_start.pack(fill="both", expand=True)


def set_frame(window: ct.CTk):
    sframe = ct.CTkFrame(window, width=950, height=600, bg_color="#2E2929")
    sframe.place(anchor="center", relx=0.5, rely=0.5)
    return sframe


def parts_frame(sframe: ct.CTkFrame, window: ct.CTk,db:Client):
    image_path = "images/2024-Tesla-Robotaxi-Concept-003-1080-removebg-preview.jpg"
    myImage = Image.open(image_path)
    myImage = myImage.resize(size=(700, 400))
    photoBack = ImageTk.PhotoImage(myImage)
    bg_start = ct.CTkLabel(
        sframe, image=photoBack, bg_color="#2E2929", fg_color="#2E2929", text=""
    )
    bg_start.image = photoBack
    bg_start.place(x=0.1, y=110)
    welcome_font = ("Arial", 40)
    login_font = ("GearedSlab-Bold", 50, "bold")
    ct.CTkLabel(
        sframe,
        text="wlcome back!",
        font=welcome_font,
        bg_color="#2E2929",
        fg_color="#542d50",
    ).place(x=180, y=85)
    ct.CTkLabel(sframe, text="login", bg_color="#2E2929", font=login_font).place(
        x=650, y=90
    )
    ct.CTkLabel(
        sframe,
        text="username",
        font=("Arial", 25, "bold"),
        fg_color="#6e676d",
        bg_color="#2E2929",
    ).place(x=550, y=200)
    myImage = Image.open("images/UsernameIcon.jpg")
    myImage = myImage.resize(size=(35, 35))
    photoBack = ImageTk.PhotoImage(myImage)
    bg_start = ct.CTkLabel(sframe, image=photoBack, bg_color="#2E2929", text="")
    bg_start.image = photoBack
    bg_start.place(x=515, y=249)

    username_var = ct.StringVar()
    username_entery = ct.CTkEntry(
        sframe,
        textvariable=username_var,
        font=("Arial", 15, "bold"),
        fg_color="#2E2929",
        bg_color="#2E2929",
        border_width=0,
        text_color="white",
        width=250,
        height=35,
    )
    username_entery.place(x=560, y=250)
    can1 = ct.CTkCanvas(
        sframe, width=350, height=1, bg="#a9a4a4", highlightthickness=False
    )
    can1.place(x=700, y=360)
    ct.CTkLabel(
        sframe,
        text="password",
        font=("Arial", 25, "bold"),
        fg_color="#6e676d",
        bg_color="#2E2929",
    ).place(x=550, y=325)
    myImage2 = Image.open("images/password_icon.jpg")
    myImage2 = myImage2.resize(size=(32, 32))
    photoBack2 = ImageTk.PhotoImage(myImage2)
    bg_start2 = ct.CTkLabel(sframe, image=photoBack2, bg_color="#2E2929", text="")
    bg_start2.image = photoBack2
    bg_start2.place(x=515, y=376)

    password_var = ct.StringVar()
    password_entery = ct.CTkEntry(
        sframe,
        textvariable=password_var,
        font=("Arial", 15, "bold"),
        fg_color="#2E2929",
        bg_color="#2E2929",
        border_width=0,
        text_color="white",
        width=250,
        height=35,
    )
    password_entery.place(x=560, y=375)
    can2 = ct.CTkCanvas(
        sframe, width=350, height=1, bg="#a9a4a4", highlightthickness=False
    )
    can2.place(x=700, y=510)
    ct.CTkButton(
        sframe,
        text="log-in",
        font=("Arial", 20, "bold"),
        fg_color="#2e1c2c",
        hover_color="#9c068a",
        bg_color="#2E2929",
        width=200,
        height=50,
        corner_radius=10,
        command=lambda: singuporinbackend.login_backend(
            username_var, password_var, window,db
        ),
    ).place(x=600, y=450)

    ct.CTkLabel(
        sframe,
        text="no account yet?",
        font=("Arial", 12, "bold"),
        fg_color="#2E2929",
        text_color="white",
    ).place(x=50, y=530)

    sign_up_button = ct.CTkButton(
        sframe,
        text="sign up now",
        font=("Arial", 12, "bold"),
        fg_color="#2e1c2c",
        hover_color="#9c068a",
        bg_color="#2E2929",
        width=100,
        height=30,
        corner_radius=10,
        command=lambda: go_to_sign_up_page(window),
    )
    sign_up_button.place(x=180, y=530)


def go_to_sign_up_page(window: ct.CTk):
    window.destroy()
    signuppage.main_sign()


def main_log():
    window = setup_window()
    match_image(window)
    db=IntitialzeDatabase()
    sframe = set_frame(window)
    parts_frame(sframe, window,db)
    window.mainloop()


if __name__ == "__main__":
    main_log()
