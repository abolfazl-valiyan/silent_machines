import customtkinter as ct
import tkinter
from PIL import Image, ImageTk
import Frontpanelbuttons
import coment
import prof
from google.cloud.firestore_v1.client import Client
from detabase import *
def setup_window():
    window = ct.CTk()
    window.geometry("1000x600")
    window.resizable(False, False)
    window.title("silent machines")
    window.configure()
    return window


def create_pand_window(window: ct.CTk):
    pandwindow = tkinter.PanedWindow(window, sashwidth=10)
    pandwindow.pack(fill="both", expand=True)
    return pandwindow


def createLeftFrame(panedwindow: tkinter.PanedWindow):
    left_fr = ct.CTkFrame(master=panedwindow, width=500, height=600)
    panedwindow.add(left_fr, stretch="never")
    return left_fr


def createRightFrame(panedwindow: tkinter.PanedWindow):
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

current_user = "user1"
def profile(tp_frame: ct.CTkFrame):
    myImage = Image.open("images/IMG_20241211_012703-removebg-preview.png")
    myImage = myImage.resize(size=(150, 150))
    photoBack = ImageTk.PhotoImage(myImage)
    
    # Save the image as a property of the button to keep the reference alive
    bg_start = ct.CTkButton(
        tp_frame, image=photoBack, text="", fg_color="#333333", hover_color="#333333", 
        command=lambda: prof.main_prof(current_user)
    )
    
    bg_start.image = photoBack  
    
    bg_start.pack(pady=15)
    




def button_of_panel(btn_frame: ct.CTkFrame, window: ct.CTk, right_fr: ct.CTkFrame,db:Client):
    my_font = ct.CTkFont(family="Verdana", size=15, weight="bold")

    ct.CTkButton(
        btn_frame,
        text="see machines",
        corner_radius=10,
        font=my_font,
        fg_color="#1f1933",
        hover_color="#0e042e",
        text_color="#FFFFFF",
        border_width=2,
        border_color="black",
        command=lambda: Frontpanelbuttons.see_cars(right_fr,db,current_user),
    ).pack(fill="both", expand=True, pady=5, padx=10)

    ct.CTkButton(
        btn_frame,
        text="shopping cart",
        corner_radius=10,
        font=my_font,
        fg_color="#1f1933",
        hover_color="#0e042e",
        text_color="#FFFFFF",
        border_width=2,
        border_color="black",
        command=lambda: Frontpanelbuttons.show_cart(right_fr,db),
    ).pack(fill="both", expand=True, pady=5, padx=10)
    ct.CTkButton(
        btn_frame,
        text="Bought machines",
        corner_radius=10,
        font=my_font,
        fg_color="#1f1933",
        hover_color="#0e042e",
        text_color="#FFFFFF",
        border_width=2,
        border_color="black",
        command=lambda: Frontpanelbuttons.show_bought_items(right_fr),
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
        command=lambda: Frontpanelbuttons.exit(window),
    ).pack(fill="both", expand=True, pady=5, padx=10)


def main_panel():
    window = setup_window()
    db=IntitialzeDatabase()
    panedwindow = create_pand_window(window)
    left_fr = createLeftFrame(panedwindow)
    right_fr = createRightFrame(panedwindow) 
    tp_frame = top_left_frame(left_fr)
    btn_frame = frame_buttons(left_fr)
    profile(tp_frame)
    button_of_panel(btn_frame, window, right_fr,db)
    window.mainloop()


if __name__ == "__main__":
    main_panel()
