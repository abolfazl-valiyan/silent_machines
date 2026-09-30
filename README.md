# 🏎️ Silent Machines

[![Python](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![GUI](https://img.shields.io/badge/GUI-CustomTkinter-1F1933?style=for-the-badge)](https://customtkinter.tomschimansky.com/)
[![Database](https://img.shields.io/badge/Database-Firebase_Firestore-FFCA28?style=for-the-badge&logo=firebase&logoColor=black)](https://firebase.google.com/)
[![Storage](https://img.shields.io/badge/Storage-JSON-6DA55F?style=for-the-badge)](https://www.json.org/)

**Silent Machines** is a feature-rich, desktop **machine (car) marketplace** application built with **Python** and **CustomTkinter**. It ships in two editions: an **offline edition** backed entirely by local JSON files, and an **online edition** that synchronizes users, shopping carts and comments through **Firebase Firestore**.

Designed as a set of self-contained screen modules, every page — from sign-in and sign-up, the loading screens, the user and admin panels, to profile management, per-machine comments and a live weather panel — lives in its own Python file, making the application easy to navigate and extend.

---

## 🗺️ System Architecture & Domain Modeling

The application follows a screen/module-driven layout where each UI window and its backend logic are split into dedicated `page` and `backend` files. The core entity map below reflects the real data model stored locally in `users.json`, `cars.json` and `comments.json`, and — for the online edition — inside the Firestore `users` and `comments` collections:

```mermaid
erDiagram
    USER ||--o{ MACHINE : "keeps in cart"
    USER ||--o{ MACHINE : "has bought"
    USER ||--o{ COMMENT : "writes"
    MACHINE ||--o{ COMMENT : "receives"

    USER {
        string username
        string password
        string city
        bool ban
        string profile_picture
    }

    MACHINE {
        string name
        string price
        string image
    }

    COMMENT {
        string username
        string comment
        datetime date
    }
```

---

## 🚀 Key Modules & Capabilities

### 🔐 1. Authentication & User Accounts (`signinpage.py` · `signuppage.py` · `singuporinbackend.py`)
* **Custom Sign-Up Validation**: Usernames must contain at least one letter and one number, passwords must be at least 8 characters long, and the city field cannot be empty.
* **Built-in Accounts**: Two built-in roles are recognized on sign-in:
  * `user` — standard buyer (browse machines, manage cart, purchase, comment)
  * `admin` — System Administrator (add machines, ban/unban and delete users), with the default credentials `admin` / `1234`
* **Ban Enforcement**: Banned users are blocked from sign-in and redirected to a dedicated ban screen (`banpanel.py`) showing a warning message.
* **Current-User Tracking**: The signed-in user is kept in global state (`global_vars.py` in the offline edition, `panelbackend.current_user` in the online edition) and used to load the panel.

### 🛒 2. Machine Marketplace & Shopping Cart (`Frontpanelbuttons.py` · `panelbackend.py`)
* **Machine Listings**: Every machine is presented with its name, price and image, loaded from `cars.json`.
* **Shopping Cart**: Machines can be added to the cart, reviewed, removed, or purchased.
* **Bought Machines**: Completed purchases move into a persistent "bought" list shown in a separate view.
* **Persistence**: Cart and purchase state are saved to the user's record in `users.json`, or to the Firestore `users` document in the online edition.
* **Exit Behavior**: Leaving the panel saves the latest cart state before the window closes.
* **Purchase Notification** (offline edition): Buying a machine triggers a Windows toast notification via `win10toast`.

### 🛡️ 3. Admin Panel (`paneladmin.py` · `frontpaneladminbuttons.py` · `paneladminbackend.py`)
* **Add Machine**: A form collecting machine name, price and an image picked from disk, then appends the machine to `cars.json`.
* **User Management**: A live user list with **Ban** / **Unban** toggles and **Delete** actions; in the online edition the ban state is also pushed to Firestore.
* **Panel Actions**: Dedicated navigation buttons for `Add machine`, `Users` and `Exit`.

### 💬 4. Per-Machine Comments (`coment.py` · online edition)
* **Comment Window**: Each machine listing opens a dedicated comment window bound to that machine (keyed by machine name).
* **Dual Storage**: Comments are saved locally to `comments.json` and uploaded to the Firestore `comments` collection in the same flow.
* **Timestamps & Refresh**: Each comment stores its username, text and `%Y-%m-%d %H:%M:%S` date, and the list is re-rendered after every submission.

### 👤 5. Profile Management (`prof.py` · `profback.py`)
* **Read-Only Identity**: The username is displayed as a read-only field.
* **Editable Details**: Password and city can be updated and persisted to `users.json`.
* **Custom Profile Picture**: A file dialog lets the user choose a new profile picture, which is then shown on the main panel as the profile button.

### 🌦️ 6. Weather Panel (`weather.py` · offline edition)
* **City-Based Lookup**: The user's saved city is resolved to coordinates through **Nominatim (geopy)** and to its timezone through **TimezoneFinder**.
* **Live Forecast**: Temperature, humidity, pressure, wind speed and the weather icon are fetched from the **OpenWeatherMap** API.
* **Local Time**: A per-second live clock displays the current time in the user's timezone using `pytz`.

---

## 🛠️ Tech Stack & Dependencies

* **Core Engine**: Python 3 with the standard Library `tkinter` as the windowing foundation
* **GUI Toolkit**: CustomTkinter (`customtkinter`) for the modern interface, plus `ttkbootstrap` progress bars on the loading screens
* **Imaging**: `Pillow` (`PIL`) for image handling and `ImageTk` rendering
* **Storage (Offline)**: Local JSON files — `users.json`, `cars.json` and `comments.json`
* **Database (Online)**: Firebase Firestore via the Firebase Admin SDK (`firebase-admin`, `google-cloud-firestore`, `google-api-core`)
* **Dialogues**: `CTkMessagebox` for in-app messages
* **Notifications (Offline)**: `win10toast` for Windows toast notifications
* **Weather Services (Offline)**: OpenWeatherMap REST API with `requests`, `geopy` (Nominatim), `timezonefinder`, `pytz` and `python-dotenv` for API-key configuration
* **Persian Text (Online)**: `arabic-reshaper` and `python-bidi` for reshaping and reordering RTL text
* **Localization Settings**: Persian (Farsi) text shaping for the "Gol ya Pooch" bonus game (`syl2.py`) and timezone-aware clocks based on each user's saved city

---

## 📂 Project Structure

```text
silent machines/
├── silent machines offline/         # JSON-backed edition (works without internet)
│   ├── adminLoadingPage.py          # Admin loading screen
│   ├── banpanel.py                  # Banned-user screen
│   ├── cars.json                    # Machine catalog
│   ├── Frontpanelbuttons.py         # Browse / cart / bought views
│   ├── frontpaneladminbuttons.py    # Admin add-machine & user views
│   ├── global_vars.py               # Shared current-user state
│   ├── loadingpage.py               # App loading screen
│   ├── panel.py                     # User main panel
│   ├── paneladmin.py                # Admin main panel
│   ├── paneladminbackend.py         # Admin backend logic (ban / delete)
│   ├── panelbackend.py              # Cart & buy backend logic
│   ├── prof.py                      # Profile window
│   ├── profback.py                  # Profile JSON helpers
│   ├── signinpage.py                # Sign-in screen (app entry point)
│   ├── signuppage.py                # Sign-up screen
│   ├── singuporinbackend.py         # Auth backend logic
│   ├── users.json                   # Registered users & carts
│   ├── weather.py                   # Weather & local-time panel
│   ├── fonts/                       # Custom fonts (GearedSlab-Bold.ttf)
│   └── images/                      # UI artwork & car photos
├── silent machines online/          # Firebase Firestore edition
│   ├── adminLoadingPage.py          # Admin loading screen
│   ├── banpanel.py                  # Banned-user screen
│   ├── cars.json                    # Machine catalog
│   ├── cert.json                    # Firebase service-account credentials
│   ├── coment.py                    # Per-machine comments (Firestore + JSON)
│   ├── comments.json                # Local comments mirror
│   ├── detabase.py                  # Firestore initialization
│   ├── Frontpanelbuttons.py         # Browse / cart / bought views
│   ├── frontpaneladminbuttons.py    # Admin add-machine & user views
│   ├── loadingpage.py               # App loading screen
│   ├── panel.py                     # User main panel
│   ├── paneladmin.py                # Admin main panel
│   ├── paneladminbackend.py         # Admin backend logic (ban / delete)
│   ├── panelbackend.py              # Cart & buy backend logic
│   ├── prof.py                      # Profile window
│   ├── profback.py                  # Profile JSON helpers
│   ├── signinpage.py                # Sign-in screen (app entry point)
│   ├── signuppage.py                # Sign-up screen
│   ├── singuporinbackend.py         # Auth backend logic (Firestore)
│   ├── syl2.py                      # "Gol ya Pooch" Persian guessing game
│   ├── users.json                   # Local users mirror
│   ├── fonts/                       # Custom fonts (GearedSlab-Bold.ttf)
│   └── images/                      # UI artwork & car photos
├── .gitignore
├── README.md
└── requirements.txt
```

---

## ⚡ Getting Started

### Option A: Offline Edition (Native Python & JSON Storage)

1. **Create and activate a virtual environment** (from the repository root):
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Enter the offline directory and launch the app**:
   ```bash
   cd "silent machines offline"
   python signinpage.py
   ```

4. **Configure the Weather API key (optional)**:
   The Weather panel reads forecasts for the signed-in user's city from OpenWeatherMap. Create a `.env` file inside the offline directory with your OpenWeatherMap API key:
   ```ini
   api_weather=your_openweathermap_api_key
   ```
   The app reads it via `python-dotenv` (`os.getenv("api_weather")`).

---

### Option B: Online Edition (Firebase Firestore Backend)

1. **Enter the online directory**:
   ```bash
   cd "silent machines online"
   ```

2. **Make sure the dependencies from the previous option are installed** (Firebase packages are included in `requirements.txt`):
   ```bash
   pip install -r requirements.txt
   ```

3. **Provide Firebase credentials**:
   `detabase.py` initializes the Firebase Admin SDK from a service-account file, so place your Firebase service-account JSON in this folder under the name `cert.json`.

4. **Launch the app**:
   ```bash
   python signinpage.py
   ```

The app always boots into the sign-in screen — see [App Screens & Authentication Flow](#-app-screens--authentication-flow) below for what happens after you sign in.

---

## 📱 App Screens & Authentication Flow

The entry point of both editions is `signinpage.py`. Every other screen is reached by navigating through the sign-in flow.

### 1. Creating an Account (Sign Up)

`signuppage.py` collects a username, password and city, and validates that:
* the username contains **at least one letter and one number**
* the password is **at least 8 characters** long
* the city field is **not empty**

Once validated, the account is written to `users.json` — and, in the online edition, also to the Firestore `users` collection (`add_to_database`).

### 2. Signing In

`signuporinbackend.py` checks the credentials and routes each login:
* **Standard user** — succeeds with a matching password, restores that user's cart, then shows the loading screen (`loadingpage.py`) followed by the user panel (`panel.py`).
* **Administrator** — the special `admin` / `1234` account is routed through the admin loading screen (`adminLoadingPage.py`) into the admin panel (`paneladmin.py`).
* **Banned user** — any account whose `ban` flag is `True` is redirected to the ban screen (`banpanel.py`).
* **Missmatch** — wrong credentials show an in-app error message and keep the user on the sign-in screen.

### 3. User Panel (`panel.py`)

The main panel uses a splittable two-pane layout:
* **See Machines** — lists all machines from `cars.json` with an *Add to cart* and a *Comment* button per entry.
* **Shopping Cart** — reviews current cart items with *Buy* and *Remove* actions.
* **Bought Machines** — shows the history of purchased machines.
* **Exit** — saves the cart and closes the application.
* The profile photo (opens `prof.py`) and the **Weather** button (offline edition only, opens `weather.py`) sit above the action buttons.

### 4. Admin Panel (`paneladmin.py`)

* **Add machine** — opens the machine form (name, price, image).
* **Users** — lists every registered account with **Ban**/**Unban** and **Delete** controls.
* **Exit** — closes the admin panel.

---

## 🧪 Localization & Time

* **Persian (Farsi) Text Support**: The online edition reshapes and reorders RTL Persian text with `arabic-reshaper` and `python-bidi`, used by the "Gol ya Pooch" (گل یا پوچ) guessing game in `syl2.py`.
* **Local Time**: The Weather panel computes the signed-in user's timezone (via `timezonefinder`) and displays a live local clock updated every second (via `pytz`).
* **City-Driven Lookup**: Each user record stores a `city` field; the offline Weather panel geocodes that city with Nominatim (`geopy`) and fetches weather for the coordinates from OpenWeatherMap.

---

## 📝 License

No license is currently declared for this project, and the repository does not include a `LICENSE` file.