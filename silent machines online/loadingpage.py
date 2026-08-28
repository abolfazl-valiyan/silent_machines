#صفحه هنگام اجرا از لاگین وسط نمی افتد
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
    window = Tk()
    window.title("Loading")
    window.resizable(False, False)
    window.overrideredirect(True)


    window.update_idletasks()


    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()


    window_width = 430
    window_height = 330


    x = (screen_width / 2) - (window_width / 2)
    y = (screen_height / 2) - (window_height / 2)
    window.geometry(f'{window_width}x{window_height}+{int(x)}+{int(y)}')

    return window

def match_loading_page(window: Tk):
    fr1 = Frame(window, width=430, height=70, bg="#4b4b4b")
    fr2 = Frame(window, width=430, height=210, bg="#4b4b4b")
    fr3 = Frame(window, width=430, height=50, bg="#4b4b4b")
    fr1.pack()
    fr2.pack()
    fr3.pack()

    Label(fr1, text="Please Wait ...", font=("Arial", 14, "bold"), fg="white", bg="#4b4b4b").place(anchor="center", relx=0.5, rely=0.5)

    myImage = Image.open("images/IMG_20241209_000047.jpg")
    myImage = myImage.resize((200, 200), )
    photoBack = ImageTk.PhotoImage(myImage)
    bg_start = Label(fr2, image=photoBack, bg="#4b4b4b")
    bg_start.image = photoBack
    bg_start.place(anchor="center", relx=0.5, rely=0.47)

    lblbar = Label(fr3, text="loading", bg="#4b4b4b", fg="black", font=("Arial", 12, "bold"))
    lblbar.place(anchor="center", relx=0.5, rely=0.15)
    progressbar = Progressbar(fr3, bootstyle="success", length=350)
    progressbar.place(anchor="center", relx=0.5, rely=0.5)
    return lblbar, progressbar

def mainLoading():
    window = setup_window()
    lblbar, progressbar = match_loading_page(window)
    loadingAnimation(lblbar, progressbar, window)
    window.mainloop()

if __name__ == "__main__":
    mainLoading()