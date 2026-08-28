import customtkinter as ct
from PIL import Image, ImageTk
import signinpage
import singuporinbackend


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


def parts_of_frame(sframe: ct.CTkFrame, window: ct.CTk):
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
        text="Sign Up Now!",
        font=sign_up_now_font,
        fg_color="#205e55",
        bg_color="#2E2929",
    ).place(x=110, y=85)

    ct.CTkLabel(
        sframe,
        text="Sign-Up",
        font=sign_up_font,
        bg_color="#2E2929",
    ).place(x=600, y=90)

    # Username Field
    ct.CTkLabel(
        sframe,
        text="Username:",
        font=("Arial", 25, "italic"),
        fg_color="#0d595c",
        bg_color="#2E2929",
    ).place(x=550, y=200)
    username_var = ct.StringVar()
    username_entry = ct.CTkEntry(
        sframe,
        textvariable=username_var,
        font=("Arial", 13, "bold"),
        bg_color="#2E2929",
        border_width=False,
        width=250,
        height=35,
        fg_color="black",
    )
    username_entry.place(x=580, y=235)

    # Password Field
    ct.CTkLabel(
        sframe,
        text="Password:",
        font=("Arial", 25, "italic"),
        fg_color="#0d595c",
        bg_color="#2E2929",
    ).place(x=550, y=300)
    password_var = ct.StringVar()
    password_entery = ct.CTkEntry(
        sframe,
        textvariable=password_var,
        font=("Arial", 13, "bold"),
        bg_color="#2E2929",
        border_width=False,
        width=250,
        height=35,
        fg_color="black",
    )
    password_entery.place(x=580, y=335)

    # City Field
    ct.CTkLabel(
        sframe,
        text="City:",
        font=("Arial", 25, "italic"),
        fg_color="#0d595c",
        bg_color="#2E2929",
    ).place(x=550, y=400)
    city_var = ct.StringVar()
    city_entry = ct.CTkEntry(
        sframe,
        textvariable=city_var,
        font=("Arial", 13, "bold"),
        bg_color="#2E2929",
        border_width=False,
        width=250,
        height=35,
        fg_color="black",
    )
    city_entry.place(x=580, y=435)

    # Sign-Up Button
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
        command=lambda: singuporinbackend.add_user_in_json(username_var, password_var, city_var)
    ).place(x=600, y=500)

    # Back Button
    ct.CTkButton(
        sframe,
        text="←",
        font=("Arial", 35),
        bg_color="#2E2929",
        fg_color="#2E2929",
        border_width=0,
        command=lambda: go_to_the_logpage(window),
    ).place(x=10, y=10)


def go_to_the_logpage(window: ct.CTk):
    window.destroy()
    signinpage.main_log()


def main_sign():
    window = setup_window()
    match_image(window)
    sframe = set_frame(window)
    parts_of_frame(sframe, window)
    window.mainloop()


if __name__ == "__main__":
    main_sign()
