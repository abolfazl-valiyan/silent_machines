import customtkinter as ct
import json
from global_vars import get_current_user
from PIL import ImageTk, Image
from geopy.geocoders import Nominatim
from dotenv import load_dotenv
import requests
from timezonefinder import TimezoneFinder
from urllib.request import urlopen
from CTkMessagebox import CTkMessagebox
import os
from io import BytesIO
import pytz
import datetime

load_dotenv()


def setup_window():
    window = ct.CTkToplevel()
    window.geometry("1000x600")
    window.resizable(False, False)
    window.iconbitmap(
        "images/2024_genesis_gmr_001_hypercar_concept_001_2800p_OgI_icon.ico"
    )
    window.title("Silent Machines")
    return window


def get_user_city():
    current_user = get_current_user()
    if not current_user:
        return "Unknown"

    try:
        with open("users.json", "r") as myfile:
            users_data = json.load(myfile)
        if current_user in users_data:
            return users_data[current_user].get("city", "Unknown")
        return "Unknown"
    except FileNotFoundError:
        return "Unknown"


def update_time(window, timezone_result, time_label):
    try:
        local_timezone = pytz.timezone(timezone_result)
        local_time = datetime.datetime.now(local_timezone)
        formatted_time = local_time.strftime("%H:%M:%S")
        time_label.configure(text=f"Local Time: {formatted_time}")
        window.after(1000, update_time, window, timezone_result, time_label)
    except Exception:
        time_label.configure(text=f"Error updating time")


def show_weather(window: ct.CTk):
    myImage = Image.open("images/rectangle.png")
    myImage = myImage.resize(size=(400, 400))
    imageShow = ImageTk.PhotoImage(myImage)
    ct.CTkLabel(window, text="", image=imageShow, bg_color="#232323").place(x=30, y=110)
    icon_lbl = ct.CTkLabel(
    window, text="", font=("Arial", 11, "bold"), fg_color="#242424", bg_color="#242424"
    )
    icon_lbl.place(x=10, y=10)

    lbl1 = ct.CTkLabel(
        window, text="Temperature", font=("Arial", 15, "bold"), bg_color="#232323"
    )
    lbl2 = ct.CTkLabel(
        window, text="Humidity", font=("Arial", 15, "bold"), bg_color="#232323"
    )
    lbl3 = ct.CTkLabel(
        window, text="Pressure", font=("Arial", 15, "bold"), bg_color="#232323"
    )
    lbl4 = ct.CTkLabel(
        window, text="Wind Speed", font=("Arial", 15, "bold"), bg_color="#232323"
    )
    lbl1_val = ct.CTkLabel(window, text="", font=("Arial", 11), bg_color="#232323")
    lbl2_val = ct.CTkLabel(window, text="", font=("Arial", 11), bg_color="#232323")
    lbl3_val = ct.CTkLabel(window, text="", font=("Arial", 11), bg_color="#232323")
    lbl4_val = ct.CTkLabel(window, text="", font=("Arial", 11), bg_color="#232323")

    lbl1.place(x=80, y=180)
    lbl2.place(x=80, y=230)
    lbl3.place(x=80, y=270)
    lbl4.place(x=80, y=320)
    lbl1_val.place(x=250, y=180)
    lbl2_val.place(x=250, y=230)
    lbl3_val.place(x=250, y=270)
    lbl4_val.place(x=250, y=320)

    city = get_user_city()
    if city == "Unknown":
        CTkMessagebox(
            window,
            title="Error",
            message="City not found for the user!",
            icon="warning",
            option_1="ok",
        )
        return

    geolocator = Nominatim(user_agent="CachLocation")
    try:
        location = geolocator.geocode(city)
        if not location:
            raise ValueError("City not found in geolocation database.")

        obj = TimezoneFinder()
        timezone_result = obj.timezone_at(lng=location.longitude, lat=location.latitude)
        if not timezone_result:
            raise ValueError("Timezone not found for the city.")

        long = round(location.longitude, 2)
        lat = round(location.latitude, 2)
        api = (
            "https://api.openweathermap.org/data/2.5/weather?lat="
            + str(location.latitude)
            + "&lon="
            + str(location.longitude)
            + "&appid="
            + str(os.getenv("api_weather"))
            + "&units=metric"
        )
        response = requests.get(api).json()
        iconjson = response["weather"][-1]["icon"]
        icon_api = "https://openweathermap.org/img/wn/" + iconjson + "@2x.png"
        with urlopen(icon_api) as url_get:
            raw_data = url_get.read()
            icon_image = Image.open(BytesIO(raw_data))
            photoback = ImageTk.PhotoImage(icon_image)
            icon_lbl.configure(image=photoback)
            icon_lbl.image = photoback
        lbl1_val.configure(text=response["main"]["temp"])
        lbl2_val.configure(text=response["main"]["pressure"])
        lbl3_val.configure(text=response["main"]["humidity"])
        lbl4_val.configure(text=response["wind"]["speed"])
        timezone_label = ct.CTkLabel(
            window,
            text=f"global position: {timezone_result}",
            font=("Arial", 14, "bold"),
        )
        lat_long_label = ct.CTkLabel(
            window,
            text=f"Longitude: {long} / Latitude: {lat}",
            font=("Arial", 14, "bold"),
        )
        time_label = ct.CTkLabel(
            window, text="Local Time: --:--:--", font=("Arial", 14, "bold")
        )
        timezone_label.place(x=750, y=200)
        lat_long_label.place(x=450, y=200)
        time_label.place(x=600, y=400)
        update_time(window, timezone_result, time_label)

    except Exception:
        CTkMessagebox(
            window,
            title="Error404",
            message=f"Could not find the city: {city}",
            icon="warning",
            option_1="ok",
        )
        return

    ct.CTkLabel(
        window,
        text=f"City: {city}",
        font=("Arial", 25, "bold"),
    ).pack(pady=10)






def main_weather():
    window = setup_window()
    show_weather(window)
    window.mainloop()


if __name__ == "__main__":
    main_weather()
