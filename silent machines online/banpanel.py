import customtkinter as ct
import tkinter
from CTkMessagebox import CTkMessagebox


def setup_window():
    window = ct.CTk()
    window.geometry("1000x600")
    window.resizable(False, False)
    window.title("silent machines")
    window.configure()
    return window


def show_masagebox():
    CTkMessagebox(
        message="You are banned from Silent Machine!!", icon="warning", option_1="ok"
    )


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


def main_ban():
    window = setup_window()
    show_masagebox()
    panedwindow = create_pand_window(window)
    left_fr = createLeftFrame(panedwindow)
    right_fr = createRightFrame(panedwindow)
    top_left_frame(left_fr)
    frame_buttons(left_fr)
    window.mainloop()


if __name__ == "__main__":
    main_ban()
