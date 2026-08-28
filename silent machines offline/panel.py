import customtkinter as ct
import tkinter
from PIL import Image as img
from PIL import ImageTk as imgtk
import panelbackend
import Frontpanelbuttons
import prof  
import weather
from global_vars import get_current_user

def setup_window():
    window = ct.CTk()
    window.geometry("1000x600")
    window.resizable(False, False)
    window.iconbitmap("images/2024_genesis_gmr_001_hypercar_concept_001_2800p_OgI_icon.ico")
    window.title("Silent Machines")
    window.configure()
    return window

def create_paned_window(window: ct.CTk):
    panedwindow = tkinter.PanedWindow(window, sashwidth=10)
    panedwindow.pack(fill="both", expand=True)
    return panedwindow

def create_left_frame(panedwindow: tkinter.PanedWindow):
    left_fr = ct.CTkFrame(master=panedwindow, width=500, height=600)
    panedwindow.add(left_fr, stretch="never")
    return left_fr

def create_right_frame(panedwindow: tkinter.PanedWindow):
    right_frame_container = ct.CTkFrame(panedwindow, width=300, height=600)
    right_frame_container.pack_propagate(False)
    panedwindow.add(right_frame_container)

    right_fr = ct.CTkScrollableFrame(master=right_frame_container)
    right_fr.pack(fill="both", expand=True)

    return right_fr

def top_left_frame(left_fr: ct.CTkFrame):
    tp_frame = ct.CTkFrame(left_fr)
    tp_frame.pack(fill="both", expand=True)
    return tp_frame

def frame_buttons(left_fr: ct.CTkFrame):
    btn_frame = ct.CTkFrame(left_fr)
    btn_frame.pack(fill="both", expand=True)
    return btn_frame
def profile(tp_frame: ct.CTkFrame):
    current_user = get_current_user()
    users = prof.load_users_from_json()
    profile_picture_path = users.get(current_user, {}).get(
        "profile_picture", r"images/IMG_20241211_012703-removebg-preview.png"
    )

    myImage = img.open(profile_picture_path)
    myImage = myImage.resize((150, 150))
    photoBack = imgtk.PhotoImage(myImage)


    bg_start = ct.CTkButton(
        tp_frame,
        image=photoBack,
        text="",
        fg_color="#333333",
        hover_color="#333333",
        command=lambda: prof.main_prof(),
    )
    bg_start.image = photoBack  
    bg_start.pack(pady=15)


def button_of_weather(tp_frame: ct.CTkFrame):
    my_font = ct.CTkFont(family="Verdana", size=15, weight="bold")
    ct.CTkButton(
        tp_frame,
        text="Weather",
        corner_radius=50,
        font=my_font,
        fg_color="#6686ba",
        hover_color="#236adb",
        text_color="#FFFFFF",
        border_width=2,
        width=50,
        height=50,
        border_color="black",
        command=lambda: weather.main_weather()
    ).pack(padx=5, pady=20)

def button_of_panel(btn_frame: ct.CTkFrame, window: ct.CTk, right_fr: ct.CTkFrame):
    my_font = ct.CTkFont(family="Verdana", size=15, weight="bold")

    ct.CTkButton(
        btn_frame,
        text="See Machines",
        corner_radius=10,
        font=my_font,
        fg_color="#1f1933",
        hover_color="#0e042e",
        text_color="#FFFFFF",
        border_width=2,
        border_color="black",
        command=lambda: Frontpanelbuttons.see_cars(right_fr)
    ).pack(fill="both", expand=True, pady=5, padx=10)

    ct.CTkButton(
        btn_frame,
        text="Shopping Cart",
        corner_radius=10,
        font=my_font,
        fg_color="#1f1933",
        hover_color="#0e042e",
        text_color="#FFFFFF",
        border_width=2,
        border_color="black",
        command=lambda: Frontpanelbuttons.show_cart(right_fr)
    ).pack(fill="both", expand=True, pady=5, padx=10)

    ct.CTkButton(
        btn_frame,
        text="Bought Machines",
        corner_radius=10,
        font=my_font,
        fg_color="#1f1933",
        hover_color="#0e042e",
        text_color="#FFFFFF",
        border_width=2,
        border_color="black",
        command=lambda: Frontpanelbuttons.show_bought_items(right_fr)
    ).pack(fill="both", expand=True, pady=5, padx=10)

    ct.CTkButton(
        btn_frame,
        text="Exit",
        corner_radius=10,
        font=my_font,
        fg_color="#1f1933",
        hover_color="#D32F2F",
        text_color="#FFFFFF",
        border_width=2,
        border_color="black",
        command=lambda: Frontpanelbuttons.exit(window)
    ).pack(fill="both", expand=True, pady=5, padx=10)

def main_panel():
    window = setup_window()
    panedwindow = create_paned_window(window)
    left_fr = create_left_frame(panedwindow)
    right_fr = create_right_frame(panedwindow)
    tp_frame = top_left_frame(left_fr)
    btn_frame = frame_buttons(left_fr)
    profile(tp_frame)
    button_of_weather(tp_frame)
    button_of_panel(btn_frame, window, right_fr)
    window.mainloop()

if __name__ == "__main__":
    main_panel()
