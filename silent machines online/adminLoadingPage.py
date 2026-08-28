# صفحه هنگام اجرا از لاگین وسط نمی افتد
from tkinter import *
from PIL import Image, ImageTk
from random import randint
from ttkbootstrap import Progressbar

count = 0


def loadingAnimation(lblbar: Label, progressbar: Progressbar, window: Tk):
    global count
    if count <= 100:
        txt = f"loading {count} %"
        lblbar.configure(text=txt)
        progressbar.configure(value=count)
        lblbar.after(500, loadingAnimation, lblbar, progressbar, window)
        count += randint(1, 30)
    else:
        window.destroy()


def setup_window():
    window_loading = Tk()
    x_monitor = window_loading.winfo_screenwidth()
    y_monitor = window_loading.winfo_screenheight()
    width = 430
    height = 330
    x = (x_monitor // 2) - (width // 2)
    y = (y_monitor // 2) - (height // 2)
    window_loading.geometry(f"{width}x{height}+{x}+{y}")
    window_loading.resizable(False, False)
    window_loading.overrideredirect(True)

    return window_loading


def match_loading_page(window: Tk):
    # frames
    fr1 = Frame(window, width=430, height=70, bg="#4b4b4b")
    fr2 = Frame(window, width=430, height=210, bg="#4b4b4b")
    fr3 = Frame(window, width=430, height=50, bg="#4b4b4b")
    fr1.pack()
    fr2.pack()
    fr3.pack()

    # title of loading
    Label(
        fr1,
        text="Please Wait ...",
        font=("Arial", 14, "bold"),
        fg="white",
        bg="#4b4b4b",
    ).place(anchor="center", relx=0.5, rely=0.5)

    # photo of loading
    myImage = Image.open("images/16668.jpg")
    photoBack = ImageTk.PhotoImage(myImage)
    bg_start = Label(fr2, image=photoBack, bg="#4b4b4b")
    bg_start.image = photoBack  # save photo in app
    bg_start.place(anchor="center", relx=0.5, rely=0.47)

    # progress bar
    lblbar = Label(
        fr3, text="loading", bg="#4b4b4b", fg="black", font=("Arial", 12, "bold")
    )
    lblbar.place(anchor="center", relx=0.5, rely=0.15)
    progressbar = Progressbar(fr3, bootstyle="success", length=350)
    progressbar.place(anchor="center", relx=0.5, rely=0.5)
    return lblbar, progressbar


def mainAdminLoading():
    window_loading = setup_window()
    lblbar, progressbar = match_loading_page(window_loading)
    loadingAnimation(lblbar, progressbar, window_loading)
    window_loading.mainloop()


if __name__ == "__main__":
    mainAdminLoading()
