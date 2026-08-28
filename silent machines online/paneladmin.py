import customtkinter as ct
import tkinter
from PIL import Image, ImageTk
import frontpaneladminbuttons



def setup_window():
    window = ct.CTk()
    window.geometry("1000x600")
    window.resizable(False, False)
    window.title("silent machines(Admin)")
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

def profile(tp_frame: ct.CTkFrame):
    myImage = Image.open("images/Kali-dragon-icon.svg.png")
    myImage = myImage.resize(size=(170, 170))
    photoBack = ImageTk.PhotoImage(myImage)
    bg_start = ct.CTkLabel(
        tp_frame, image=photoBack, text="", fg_color="#333333"
    )
    bg_start.image = photoBack 
    bg_start.pack(pady=15)

def button_of_panel(btn_frame: ct.CTkFrame, window: ct.CTk, right_fr: ct.CTkFrame):
    my_font = ct.CTkFont(family="Verdana", size=15, weight="bold")

    ct.CTkButton(
        btn_frame,
        text="Add machine",
        width=175,
        corner_radius=10,
        font=my_font,
        fg_color="#360311",
        hover_color="#26020c",
        text_color="#FFFFFF",
        border_width=2,
        border_color="black",
        command=lambda:frontpaneladminbuttons.add_machine_form(right_fr)
    ).pack(fill="both", expand=True, pady=5, padx=10)

    ct.CTkButton(
        btn_frame,
        text="Users",
        corner_radius=10,
        font=my_font,
        fg_color="#360311",
        hover_color="#26020c",
        text_color="#FFFFFF",
        border_width=2,
        border_color="black",
        command=lambda:frontpaneladminbuttons.see_users(right_fr)).pack(fill="both", expand=True, pady=5, padx=10)


    ct.CTkButton(
        btn_frame,
        text="Exit",
        corner_radius=10,
        font=my_font,
        fg_color="#360311",
        hover_color="#D32F2F",
        text_color="#FFFFFF",
        border_width=2,
        border_color="black",
        command=lambda:frontpaneladminbuttons.exit(window)
        
    ).pack(fill="both", expand=True, pady=5, padx=10)



def main_panel_admin():
    window = setup_window()
    panedwindow = create_pand_window(window)
    left_fr = createLeftFrame(panedwindow)
    right_fr = createRightFrame(panedwindow)
    tp_frame = top_left_frame(left_fr)
    btn_frame = frame_buttons(left_fr)
    profile(tp_frame)
    button_of_panel(btn_frame,window,right_fr)
    window.mainloop()


if __name__ == "__main__":
    main_panel_admin()
