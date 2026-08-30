import os
import json
import shutil
import uuid
import hashlib
from datetime import datetime, date, timedelta
import tkinter as tk
from tkinter import messagebox, ttk, filedialog
from PIL import Image, ImageTk
from tkcalendar import Calendar

# ---------------- Design System & Color Palette ----------------

COLOR_BG = "#F8FAFC"          # Slate 50
COLOR_SURFACE = "#FFFFFF"     # Pure White Card
COLOR_BORDER = "#E2E8F0"      # Slate 200
COLOR_TEXT_MAIN = "#0F172A"   # Slate 900
COLOR_TEXT_MUTED = "#64748B"  # Slate 500

COLOR_PRIMARY = "#2563EB"     # Royal Blue
COLOR_PRIMARY_HOVER = "#1D4ED8"
COLOR_SUCCESS = "#10B981"     # Emerald
COLOR_SUCCESS_HOVER = "#059669"
COLOR_DANGER = "#EF4444"      # Red
COLOR_DANGER_HOVER = "#DC2626"
COLOR_WARNING = "#F59E0B"     # Amber
COLOR_WARNING_HOVER = "#D97706"
COLOR_INFO = "#06B6D4"        # Cyan
COLOR_INFO_HOVER = "#0891B2"

FONT_TITLE = ("Segoe UI", 16, "bold")
FONT_SUBTITLE = ("Segoe UI", 12, "bold")
FONT_BODY = ("Segoe UI", 10)
FONT_BODY_BOLD = ("Segoe UI", 10, "bold")
FONT_SMALL = ("Segoe UI", 9)
FONT_CARD_NUM = ("Segoe UI", 20, "bold")

# Window Dimensions
MAIN_WINDOW_WIDTH = 1080
MAIN_WINDOW_HEIGHT = 740
DETAIL_WINDOW_WIDTH = 680
DETAIL_WINDOW_HEIGHT = 440
LOGIN_WINDOW_WIDTH = 380
LOGIN_WINDOW_HEIGHT = 420

DETAIL_LEFT_PANEL_WIDTH = 270
DETAIL_RIGHT_PANEL_WIDTH = DETAIL_WINDOW_WIDTH - DETAIL_LEFT_PANEL_WIDTH - 30
DETAIL_PANEL_HEIGHT = DETAIL_WINDOW_HEIGHT - 30
ROOM_IMAGE_WIDTH = DETAIL_RIGHT_PANEL_WIDTH
ROOM_IMAGE_HEIGHT = DETAIL_PANEL_HEIGHT - 50

# Base File Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGES_DIR = os.path.join(BASE_DIR, "pyproj")
ROOMS_FILE = os.path.join(BASE_DIR, "rooms_data.json")
USER_FILE = os.path.join(BASE_DIR, "users.json")
LOG_FILE = os.path.join(BASE_DIR, "reports_logs.json")

BACKGROUND_IMAGE_PATH = "background.png"
LOGO_IMAGE_PATH = "hotel_logo.png"

ROOM_IMAGE_PATHS = {
    "101": "room101.png", "102": "room102.png", "103": "room103.png", "104": "room104.png",
    "105": "room105.png", "106": "room106.png", "107": "room107.png", "108": "room108.png",
    "201": "room201.png", "202": "room202.png", "203": "room203.png", "204": "room204.png",
    "205": "room205.png", "206": "room206.png", "207": "room207.png", "208": "room208.png",
    "301": "room301.png", "302": "room302.png", "303": "room303.png", "304": "room304.png",
    "305": "room305.png", "401": "room401.png", "402": "room402.png", "403": "room403.png",
    "404": "room404.png", "405": "room405.png", "501": "room501.png", "502": "room502.png",
    "503": "room503.png", "504": "room504.png", "505": "room505.png",
}

BATHROOM_IMAGE_PATHS = {
    "101": "bathroom101.png", "102": "bathroom102.png", "103": "bathroom103.png", "104": "bathroom104.png",
    "105": "bathroom105.png", "106": "bathroom106.png", "107": "bathroom107.png", "108": "bathroom108.png",
    "201": "bathroom201.png", "202": "bathroom202.png", "203": "bathroom203.png", "204": "bathroom204.png",
    "205": "bathroom205.png", "206": "bathroom206.png", "207": "bathroom207.png", "208": "bathroom208.png",
    "301": "bathroom301.png", "302": "bathroom302.png", "303": "bathroom303.png", "304": "bathroom304.png",
    "305": "bathroom305.png", "401": "bathroom401.png", "402": "bathroom402.png", "403": "bathroom403.png",
    "404": "bathroom404.png", "405": "bathroom405.png", "501": "bathroom501.png", "502": "bathroom502.png",
    "503": "bathroom503.png", "504": "bathroom504.png", "505": "bathroom505.png"
}

FACILITIES_IMAGES = [
    ("gym.png", "Fitness Center"),
    ("swimming pool.png", "Swimming Pool"),
]

GALLERY_IMAGES = [
    ("swimming pool.png", "Main Pool"),
    ("swimming pool 2.png", "Pool View 2"),
    ("swimming pool 3.png", "Pool View 3"),
    ("gym.png", "Fitness Center"),
    ("restaurant.png", "Restaurant"),
    ("reception.png", "Front Desk Reception"),
    ("spa.png", "Spa & Wellness"),
    ("jacuzzi.png", "Jacuzzi Suite"),
    ("conference hall.png", "Conference Hall"),
    ("shopping complex.png", "Shopping Complex"),
    ("view1.png", "Atrium View 1"),
    ("view2.png", "Courtyard View 2"),
    ("view3.png", "Exterior View 3"),
    ("view4.png", "Hallway View 4"),
]


# ---------------- Styling & Asset Helpers ----------------

def apply_global_styles():
    style = ttk.Style()
    style.theme_use("clam")

    # Custom Treeview Styling
    style.configure("Treeview",
                    background=COLOR_SURFACE,
                    foreground=COLOR_TEXT_MAIN,
                    rowheight=32,
                    fieldbackground=COLOR_SURFACE,
                    font=FONT_BODY,
                    borderwidth=0)
    style.configure("Treeview.Heading",
                    background=COLOR_BG,
                    foreground=COLOR_TEXT_MAIN,
                    font=FONT_BODY_BOLD,
                    padding=(8, 6),
                    relief="flat")
    style.map("Treeview.Heading",
              background=[("active", COLOR_BORDER)])
    style.map("Treeview",
              background=[("selected", "#EFF6FF")],
              foreground=[("selected", COLOR_PRIMARY)])

    # Custom Notebook (Tabs) Styling
    style.configure("TNotebook", background=COLOR_BG, borderwidth=0)
    style.configure("TNotebook.Tab",
                    background=COLOR_BG,
                    foreground=COLOR_TEXT_MUTED,
                    font=FONT_BODY_BOLD,
                    padding=(18, 10),
                    borderwidth=0)
    style.map("TNotebook.Tab",
              background=[("selected", COLOR_SURFACE), ("active", "#F1F5F9")],
              foreground=[("selected", COLOR_PRIMARY), ("active", COLOR_TEXT_MAIN)])


def create_styled_button(parent, text, command, bg_color=COLOR_PRIMARY, hover_color=COLOR_PRIMARY_HOVER, fg_color="white", font=FONT_BODY_BOLD, width=None, height=None, padx=12, pady=6):
    btn = tk.Button(parent, text=text, command=command, bg=bg_color, fg=fg_color,
                    activebackground=hover_color, activeforeground=fg_color,
                    font=font, relief="flat", cursor="hand2", bd=0, padx=padx, pady=pady)
    if width:
        btn.config(width=width)
    if height:
        btn.config(height=height)

    def on_enter(e):
        btn.config(bg=hover_color)

    def on_leave(e):
        btn.config(bg=bg_color)

    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    return btn


def img_path(*parts):
    return os.path.join(IMAGES_DIR, *parts)


def ensure_image_dirs():
    try:
        os.makedirs(IMAGES_DIR, exist_ok=True)
    except Exception as e:
        print("Error creating image directories:", e)


def room_image_path(room_number):
    filename = ROOM_IMAGE_PATHS.get(str(room_number), f"room{room_number}.png")
    return img_path(filename)


def bathroom_image_path(room_number):
    filename = BATHROOM_IMAGE_PATHS.get(str(room_number), f"bathroom{room_number}.png")
    return img_path(filename)


# ---------------- Security & Helpers ----------------

def hash_password(raw_password):
    return hashlib.sha256(raw_password.encode("utf-8")).hexdigest()


def _looks_hashed(password):
    return isinstance(password, str) and len(password) == 64 and all(c in "0123456789abcdef" for c in password.lower())


def add_log_entry(event_text):
    entry = {"timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "event": event_text}
    logs = load_log_entries()
    logs.append(entry)
    logs = logs[-25:]
    try:
        with open(LOG_FILE, "w") as f:
            json.dump(logs, f, indent=4)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save log entry: {e}")


def load_log_entries():
    if os.path.exists(LOG_FILE):
        try:
            with open(LOG_FILE, "r") as f:
                return json.load(f)
        except Exception:
            return []
    return []


def clear_logs():
    try:
        with open(LOG_FILE, "w") as f:
            json.dump([], f, indent=4)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to clear logs: {e}")


default_users = {"staff": {"password": hash_password("staff123"), "role": "staff"}}


def load_users():
    if os.path.exists(USER_FILE):
        try:
            with open(USER_FILE, "r") as f:
                data = json.load(f)
        except Exception:
            return default_users

        migrated = False
        for uname, info in data.items():
            pw = info.get("password", "")
            if not _looks_hashed(pw):
                info["password"] = hash_password(pw)
                migrated = True
        if migrated:
            save_users(data)
        return data
    else:
        save_users(default_users)
        return default_users


def save_users(data):
    try:
        with open(USER_FILE, "w") as f:
            json.dump(data, f, indent=4)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save user data: {e}")


default_rooms_data = [
    {
        "room_number": 101, "room_type": "Single", "area": "200 sq. ft.", "view_type": "City View",
        "bed_type": "Twin Beds", "ac": True, "features": ["Closet", "Blackout Curtains"],
        "equipment": ["TV", "Hairdryer"], "rate_plan": "Room Only", "special_features": [],
        "customization": ["Extra Bed"], "status": "available", "bookings": [], "cleaning_status": "Cleaned"
    }
]


def sort_column(tv, col, reverse):
    data_list = [(tv.set(k, col), k) for k in tv.get_children('')]
    if col in ["Checkout", "Check-in", "Check-in Date", "Checkout Date"]:
        def convert_date(s):
            try:
                return datetime.strptime(s, "%Y-%m-%d")
            except Exception:
                return datetime.max
        data_list = [(convert_date(val), k) for (val, k) in data_list]
    elif col in ["Rate", "Amount", "Room"]:
        def convert_numeric(s):
            try:
                return float(str(s).replace("$", ""))
            except Exception:
                return 0.0
        data_list = [(convert_numeric(val), k) for (val, k) in data_list]
    else:
        data_list.sort(key=lambda t: str(t[0]).lower(), reverse=reverse)

    if col in ["Checkout", "Check-in", "Check-in Date", "Checkout Date", "Rate", "Amount", "Room"]:
        data_list.sort(key=lambda t: t[0], reverse=reverse)

    for index, (_, k) in enumerate(data_list):
        tv.move(k, '', index)
    tv.heading(col, command=lambda: sort_column(tv, col, not reverse))


def ensure_booking_ids(rooms):
    changed = False
    for room in rooms:
        for b in room.get("bookings", []):
            if not b.get("booking_id"):
                b["booking_id"] = uuid.uuid4().hex
                changed = True
    return changed


def room_is_occupied(room):
    today = date.today()
    for b in room.get("bookings", []):
        if b.get("status", "active") == "active":
            try:
                ci = datetime.strptime(b["checkin_date"], "%Y-%m-%d").date()
                co = datetime.strptime(b["checkout_date"], "%Y-%m-%d").date()
                if ci <= today < co:
                    return True
            except Exception:
                continue
    return False


def update_bookings(rooms):
    today = date.today()
    updated = ensure_booking_ids(rooms)
    for room in rooms:
        if room.get("status") == "Unavailable":
            continue
        new_bookings = []
        for booking in room.get("bookings", []):
            try:
                co = datetime.strptime(booking["checkout_date"], "%Y-%m-%d").date()
            except Exception:
                new_bookings.append(booking)
                continue
            if co > today:
                new_bookings.append(booking)
            elif booking.get("payment_status") == "Pending":
                new_bookings.append(booking)
            else:
                add_log_entry(f"Booking archived: Room {room['room_number']} for {booking.get('guest')}.")
                updated = True
        room["bookings"] = new_bookings
        if room.get("status") != "Unavailable":
            new_status = "occupied" if room_is_occupied(room) else "available"
            if room.get("status") != new_status:
                room["status"] = new_status
                updated = True
    return updated


def get_earliest_available_checkin(room):
    today = date.today()
    intervals = []
    for b in room.get("bookings", []):
        if b.get("status", "active") == "active":
            try:
                ci = datetime.strptime(b["checkin_date"], "%Y-%m-%d").date()
                co = datetime.strptime(b["checkout_date"], "%Y-%m-%d").date()
                intervals.append((ci, co))
            except Exception:
                continue
    candidate = today
    moved = True
    while moved:
        moved = False
        for ci, co in intervals:
            if ci <= candidate < co:
                candidate = co
                moved = True
    return candidate


def get_next_conflict_after(room, start_date):
    upcoming = []
    for b in room.get("bookings", []):
        if b.get("status", "active") == "active":
            try:
                ci = datetime.strptime(b["checkin_date"], "%Y-%m-%d").date()
                if ci > start_date:
                    upcoming.append(ci)
            except Exception:
                continue
    return min(upcoming) if upcoming else None


def compute_rate(checkin_date, checkout_date, base_rate):
    if checkout_date <= checkin_date:
        return 0
    return (checkout_date - checkin_date).days * base_rate


def check_booking_conflict(room, new_checkin, new_checkout):
    for booking in room.get("bookings", []):
        if booking.get("status", "active") != "active":
            continue
        try:
            existing_ci = datetime.strptime(booking["checkin_date"], "%Y-%m-%d").date()
            existing_co = datetime.strptime(booking["checkout_date"], "%Y-%m-%d").date()
        except Exception:
            continue
        if new_checkin < existing_co and existing_ci < new_checkout:
            return True
    return False


# ---------------- Login Window ----------------

class LoginWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Hotel Management System")
        self.geometry(f"{LOGIN_WINDOW_WIDTH}x{LOGIN_WINDOW_HEIGHT}")
        self.configure(bg=COLOR_BG)
        self.resizable(False, False)
        apply_global_styles()

        card = tk.Frame(self, bg=COLOR_SURFACE, highlightbackground=COLOR_BORDER, highlightthickness=1)
        card.place(relx=0.5, rely=0.5, anchor="center", width=340, height=370)

        # Header Icon / Title
        tk.Label(card, text="🏨", font=("Segoe UI Emoji", 26), bg=COLOR_SURFACE).pack(pady=(20, 4))
        tk.Label(card, text="Welcome Back", font=FONT_TITLE, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack()
        tk.Label(card, text="Please enter your credentials", font=FONT_SMALL, bg=COLOR_SURFACE, fg=COLOR_TEXT_MUTED).pack(pady=(0, 15))

        # Fields
        field_frame = tk.Frame(card, bg=COLOR_SURFACE)
        field_frame.pack(fill=tk.X, padx=24)

        tk.Label(field_frame, text="Username", font=FONT_BODY_BOLD, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack(anchor="w")
        self.username_entry = tk.Entry(field_frame, font=FONT_BODY, bg="#F8FAFC", relief="flat", highlightthickness=1, highlightbackground=COLOR_BORDER)
        self.username_entry.pack(fill=tk.X, pady=(4, 12), ipady=5)

        tk.Label(field_frame, text="Password", font=FONT_BODY_BOLD, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack(anchor="w")
        self.password_entry = tk.Entry(field_frame, show="*", font=FONT_BODY, bg="#F8FAFC", relief="flat", highlightthickness=1, highlightbackground=COLOR_BORDER)
        self.password_entry.pack(fill=tk.X, pady=(4, 16), ipady=5)

        # Actions
        btn_login = create_styled_button(card, "Sign In", self.login, bg_color=COLOR_PRIMARY, hover_color=COLOR_PRIMARY_HOVER, width=28, pady=8)
        btn_login.pack(padx=24, pady=(0, 8))

        btn_reg = create_styled_button(card, "Create Guest Account", self.register, bg_color="#F1F5F9", hover_color=COLOR_BORDER, fg_color=COLOR_TEXT_MAIN, font=FONT_BODY, width=28, pady=6)
        btn_reg.pack(padx=24)

    def login(self):
        users = load_users()
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        if username in users and users[username]["password"] == hash_password(password):
            role = users[username]["role"]
            messagebox.showinfo("Login Successful", f"Welcome back, {username}!")
            self.destroy()
            if role == "staff":
                app = AdminInterface()
            else:
                app = CustomerInterface(username)
            app.mainloop()
        else:
            messagebox.showerror("Login Failed", "Invalid username or password.")

    def register(self):
        reg_win = tk.Toplevel(self)
        reg_win.title("Guest Registration")
        reg_win.geometry("340x380")
        reg_win.configure(bg=COLOR_SURFACE)
        reg_win.resizable(False, False)

        tk.Label(reg_win, text="Register New Account", font=FONT_TITLE, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack(pady=(20, 15))

        f_frame = tk.Frame(reg_win, bg=COLOR_SURFACE)
        f_frame.pack(fill=tk.X, padx=25)

        tk.Label(f_frame, text="Username", font=FONT_BODY_BOLD, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack(anchor="w")
        new_u = tk.Entry(f_frame, font=FONT_BODY, bg="#F8FAFC", relief="flat", highlightthickness=1, highlightbackground=COLOR_BORDER)
        new_u.pack(fill=tk.X, pady=(2, 10), ipady=4)

        tk.Label(f_frame, text="Password", font=FONT_BODY_BOLD, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack(anchor="w")
        new_p = tk.Entry(f_frame, show="*", font=FONT_BODY, bg="#F8FAFC", relief="flat", highlightthickness=1, highlightbackground=COLOR_BORDER)
        new_p.pack(fill=tk.X, pady=(2, 10), ipady=4)

        tk.Label(f_frame, text="Confirm Password", font=FONT_BODY_BOLD, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack(anchor="w")
        conf_p = tk.Entry(f_frame, show="*", font=FONT_BODY, bg="#F8FAFC", relief="flat", highlightthickness=1, highlightbackground=COLOR_BORDER)
        conf_p.pack(fill=tk.X, pady=(2, 16), ipady=4)

        def submit_registration():
            users = load_users()
            username = new_u.get().strip()
            pw = new_p.get().strip()
            cpw = conf_p.get().strip()

            if not username or not pw:
                messagebox.showerror("Error", "All fields are required.")
                return
            if pw != cpw:
                messagebox.showerror("Error", "Passwords do not match.")
                return
            if username in users:
                messagebox.showerror("Error", "Username is already taken.")
                return

            users[username] = {"password": hash_password(pw), "role": "customer"}
            save_users(users)
            messagebox.showinfo("Success", "Account created successfully! You can now log in.")
            reg_win.destroy()

        create_styled_button(reg_win, "Register Account", submit_registration, bg_color=COLOR_SUCCESS, hover_color=COLOR_SUCCESS_HOVER, width=24, pady=8).pack(pady=10)


# ---------------- Customer Interface ----------------

class CustomerInterface(tk.Tk):
    def __init__(self, username):
        super().__init__()
        self.title(f"Hotel Guest Portal - {username}")
        self.geometry(f"{MAIN_WINDOW_WIDTH}x{MAIN_WINDOW_HEIGHT}")
        self.configure(bg=COLOR_BG)
        self.username = username
        self.file_name = ROOMS_FILE
        self.rooms = self.load_rooms_data()
        self.gallery_images = []
        apply_global_styles()
        self.create_widgets()

    def load_rooms_data(self):
        if os.path.exists(self.file_name):
            try:
                with open(self.file_name, "r") as f:
                    rooms = json.load(f)
            except Exception:
                rooms = default_rooms_data
        else:
            rooms = default_rooms_data

        if update_bookings(rooms):
            self.save_rooms_data(rooms)
        return rooms

    def save_rooms_data(self, rooms=None):
        if rooms is None:
            rooms = self.rooms
        try:
            with open(self.file_name, "w") as f:
                json.dump(rooms, f, indent=4)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save room data: {e}")

    def create_widgets(self):
        # App Bar Header
        header = tk.Frame(self, bg=COLOR_SURFACE, height=65, highlightbackground=COLOR_BORDER, highlightthickness=1)
        header.pack(fill=tk.X, side=tk.TOP)
        header.pack_propagate(False)

        brand_frame = tk.Frame(header, bg=COLOR_SURFACE)
        brand_frame.pack(side=tk.LEFT, padx=20)

        logo_path = img_path(LOGO_IMAGE_PATH)
        if os.path.exists(logo_path):
            try:
                logo_img = Image.open(logo_path).resize((40, 40), Image.LANCZOS)
                self.logo_photo = ImageTk.PhotoImage(logo_img)
                tk.Label(brand_frame, image=self.logo_photo, bg=COLOR_SURFACE).pack(side=tk.LEFT, padx=(0, 10))
            except Exception:
                pass

        tk.Label(brand_frame, text="Grand Horizon Resort", font=FONT_TITLE, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack(side=tk.LEFT)

        action_frame = tk.Frame(header, bg=COLOR_SURFACE)
        action_frame.pack(side=tk.RIGHT, padx=20)

        user_badge = tk.Label(action_frame, text=f"👤 {self.username}", font=FONT_BODY_BOLD, bg="#EFF6FF", fg=COLOR_PRIMARY, padx=12, pady=6)
        user_badge.pack(side=tk.LEFT, padx=(0, 10))

        create_styled_button(action_frame, "🏞 View Gallery", self.open_gallery, bg_color="#F1F5F9", hover_color=COLOR_BORDER, fg_color=COLOR_TEXT_MAIN, font=FONT_BODY_BOLD).pack(side=tk.LEFT)

        # Main Layout (Rooms & Bookings)
        content_frame = tk.Frame(self, bg=COLOR_BG)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)

        # Section: Room Grid
        room_section = tk.Frame(content_frame, bg=COLOR_BG)
        room_section.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        tk.Label(room_section, text="Explore & Reserve Rooms", font=FONT_TITLE, bg=COLOR_BG, fg=COLOR_TEXT_MAIN).pack(anchor="w", pady=(0, 8))

        self.rooms_container = tk.Frame(room_section, bg=COLOR_SURFACE, highlightbackground=COLOR_BORDER, highlightthickness=1)
        self.rooms_container.pack(fill=tk.BOTH, expand=True)
        self.populate_rooms()

        # Section: Active Bookings Table
        booking_section = tk.Frame(content_frame, bg=COLOR_BG)
        booking_section.pack(fill=tk.X, side=tk.BOTTOM)

        tk.Label(booking_section, text="My Active Bookings", font=FONT_SUBTITLE, bg=COLOR_BG, fg=COLOR_TEXT_MAIN).pack(anchor="w", pady=(8, 4))
        self.bookings_frame = tk.Frame(booking_section, bg=COLOR_SURFACE, highlightbackground=COLOR_BORDER, highlightthickness=1)
        self.bookings_frame.pack(fill=tk.X)
        self.populate_my_bookings()

    def open_gallery(self):
        gallery_win = tk.Toplevel(self)
        gallery_win.title("Hotel Amenities Gallery")
        gallery_win.geometry("860x620")
        gallery_win.configure(bg=COLOR_BG)

        header = tk.Frame(gallery_win, bg=COLOR_SURFACE, highlightbackground=COLOR_BORDER, highlightthickness=1, pady=12)
        header.pack(fill=tk.X)
        tk.Label(header, text="Explore Resort Facilities", font=FONT_TITLE, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack()

        container = tk.Frame(gallery_win, bg=COLOR_BG)
        container.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        canvas = tk.Canvas(container, bg=COLOR_BG, highlightthickness=0)
        scrollbar = ttk.Scrollbar(container, orient=tk.VERTICAL, command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=COLOR_BG)

        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.gallery_images = []
        for idx, (filename, label) in enumerate(GALLERY_IMAGES):
            path = img_path(filename)
            card = tk.Frame(scrollable_frame, bg=COLOR_SURFACE, highlightbackground=COLOR_BORDER, highlightthickness=1, padx=8, pady=8)
            card.grid(row=idx // 3, column=idx % 3, padx=10, pady=10)

            if os.path.exists(path):
                try:
                    img = Image.open(path).resize((230, 150), Image.LANCZOS)
                    photo = ImageTk.PhotoImage(img)
                    self.gallery_images.append(photo)
                    tk.Label(card, image=photo, bg=COLOR_SURFACE).pack()
                except Exception:
                    tk.Label(card, text="[Image Unavailable]", width=28, height=8, bg="#F1F5F9").pack()
            else:
                tk.Label(card, text="[Image Unavailable]", width=28, height=8, bg="#F1F5F9").pack()

            tk.Label(card, text=label, font=FONT_BODY_BOLD, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack(pady=(6, 2))

    def populate_rooms(self):
        for widget in self.rooms_container.winfo_children():
            widget.destroy()

        def available_for_user(room):
            if room.get("status") == "Unavailable":
                return False
            for b in room.get("bookings", []):
                if b.get("guest") == self.username and b.get("status", "active") == "active":
                    return False
            return True

        available_rooms = [r for r in self.rooms if available_for_user(r)]
        if not available_rooms:
            tk.Label(self.rooms_container, text="No rooms currently available for reservation.", font=FONT_BODY, bg=COLOR_SURFACE, fg=COLOR_TEXT_MUTED).pack(pady=40)
            return

        canvas = tk.Canvas(self.rooms_container, bg=COLOR_SURFACE, highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.rooms_container, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=COLOR_SURFACE)

        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        scrollbar.pack(side="right", fill="y", pady=10)

        rates = {"Single": 100, "Double": 150, "Deluxe": 200, "Executive": 250, "Suite": 300}
        cols = 4

        for idx, room in enumerate(available_rooms):
            occupied = room_is_occupied(room)
            card = tk.Frame(scrollable_frame, bg=COLOR_SURFACE, highlightbackground=COLOR_BORDER, highlightthickness=1, padx=12, pady=10)
            card.grid(row=idx // cols, column=idx % cols, padx=8, pady=8, sticky="nsew")

            # Room Header Info
            top_bar = tk.Frame(card, bg=COLOR_SURFACE)
            top_bar.pack(fill=tk.X)
            tk.Label(top_bar, text=f"Room {room['room_number']}", font=FONT_SUBTITLE, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack(side=tk.LEFT)

            status_color = "#FEF3C7" if occupied else "#D1FAE5"
            status_fg = "#92400E" if occupied else "#065F46"
            status_text = "Occupied" if occupied else "Available"

            status_pill = tk.Label(top_bar, text=status_text, font=FONT_SMALL, bg=status_color, fg=status_fg, padx=6, pady=2)
            status_pill.pack(side=tk.RIGHT)

            # Details
            tk.Label(card, text=f"Type: {room.get('room_type')}", font=FONT_BODY, bg=COLOR_SURFACE, fg=COLOR_TEXT_MUTED).pack(anchor="w", pady=(4, 0))
            price = rates.get(room.get('room_type'), 100)
            tk.Label(card, text=f"${price} / night", font=FONT_BODY_BOLD, bg=COLOR_SURFACE, fg=COLOR_PRIMARY).pack(anchor="w", pady=(2, 8))

            btn = create_styled_button(card, "View & Reserve", lambda r=room: self.open_room_detail(r),
                                       bg_color=COLOR_PRIMARY, hover_color=COLOR_PRIMARY_HOVER, width=16, pady=4)
            btn.pack(fill=tk.X)

    def populate_my_bookings(self):
        for widget in self.bookings_frame.winfo_children():
            widget.destroy()

        columns = ("Room", "Type", "Check-in", "Checkout", "Rate", "Payment", "Status")
        tree = ttk.Treeview(self.bookings_frame, columns=columns, show="headings", height=4)
        for col in columns:
            tree.heading(col, text=col, command=lambda c=col: sort_column(tree, c, False))
            tree.column(col, width=120, anchor="center")
        tree.pack(fill=tk.X, padx=10, pady=10)

        for room in self.rooms:
            for b in room.get("bookings", []):
                if b.get("guest") == self.username and b.get("status", "active") == "active":
                    today = date.today()
                    try:
                        ci = datetime.strptime(b["checkin_date"], "%Y-%m-%d").date()
                        co = datetime.strptime(b["checkout_date"], "%Y-%m-%d").date()
                        stay_status = "Upcoming" if today < ci else ("Ongoing" if today < co else "Completed")
                    except Exception:
                        stay_status = "N/A"
                    tree.insert("", "end", iid=b.get("booking_id"), values=(
                        room["room_number"], room["room_type"], b.get("checkin_date", "N/A"),
                        b.get("checkout_date", "N/A"), f"${b.get('calculated_rate', 0)}",
                        b.get("payment_status", "Pending"), stay_status
                    ))

        btn_bar = tk.Frame(self.bookings_frame, bg=COLOR_SURFACE)
        btn_bar.pack(fill=tk.X, padx=10, pady=(0, 10))

        create_styled_button(btn_bar, "Cancel / Early Checkout", lambda: self.force_checkout_customer(tree),
                             bg_color=COLOR_DANGER, hover_color=COLOR_DANGER_HOVER, pady=4).pack(side=tk.RIGHT)

    def force_checkout_customer(self, tree):
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a booking from the list.")
            return

        booking_id = selected[0]
        item = tree.item(booking_id)
        room_number = item["values"][0]
        today = date.today()

        for room in self.rooms:
            if str(room["room_number"]) == str(room_number):
                new_bookings = []
                for b in room.get("bookings", []):
                    if b.get("booking_id") == booking_id and b.get("guest") == self.username and b.get("status", "active") == "active":
                        try:
                            ci = datetime.strptime(b["checkin_date"], "%Y-%m-%d").date()
                        except Exception:
                            ci = today
                        if today < ci:
                            note = " (Paid - refund required)" if b.get("payment_status") == "Paid" else ""
                            add_log_entry(f"Cancellation: Room {room_number} by {self.username} canceled before check-in.{note}")
                        else:
                            b["status"] = "force_checked_out"
                            add_log_entry(f"Force Checkout: Room {room_number} by {self.username} marked checked out.")
                            new_bookings.append(b)
                    else:
                        new_bookings.append(b)
                room["bookings"] = new_bookings
                break

        self.save_rooms_data()
        self.populate_rooms()
        self.populate_my_bookings()
        messagebox.showinfo("Success", f"Checkout processed for Room {room_number}.")

    def open_room_detail(self, room):
        win = tk.Toplevel(self)
        win.title(f"Room {room['room_number']} Details")
        win.geometry(f"{DETAIL_WINDOW_WIDTH}x{DETAIL_WINDOW_HEIGHT}")
        win.configure(bg=COLOR_BG)
        win.resizable(False, False)

        left_frame = tk.Frame(win, bg=COLOR_SURFACE, highlightbackground=COLOR_BORDER, highlightthickness=1, padx=15, pady=15)
        left_frame.place(x=15, y=15, width=DETAIL_LEFT_PANEL_WIDTH, height=DETAIL_PANEL_HEIGHT)

        right_frame = tk.Frame(win, bg=COLOR_SURFACE, highlightbackground=COLOR_BORDER, highlightthickness=1, padx=10, pady=10)
        right_frame.place(x=DETAIL_LEFT_PANEL_WIDTH + 25, y=15, width=DETAIL_RIGHT_PANEL_WIDTH, height=DETAIL_PANEL_HEIGHT)

        # Specifications
        tk.Label(left_frame, text=f"Room {room['room_number']}", font=FONT_TITLE, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack(anchor="w")
        tk.Label(left_frame, text=f"{room.get('room_type')} Suite", font=FONT_BODY_BOLD, bg=COLOR_SURFACE, fg=COLOR_PRIMARY).pack(anchor="w", pady=(0, 10))

        details = [
            ("Area", room.get("area", "N/A")),
            ("View", room.get("view_type", "N/A")),
            ("Bed", room.get("bed_type", "N/A")),
            ("Climate", "Air Conditioned" if room.get("ac") else "Standard"),
            ("Rate Plan", room.get("rate_plan", "Room Only")),
        ]

        for label, val in details:
            row = tk.Frame(left_frame, bg=COLOR_SURFACE)
            row.pack(fill=tk.X, pady=2)
            tk.Label(row, text=f"{label}:", font=FONT_SMALL, bg=COLOR_SURFACE, fg=COLOR_TEXT_MUTED).pack(side=tk.LEFT)
            tk.Label(row, text=val, font=FONT_BODY_BOLD, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack(side=tk.RIGHT)

        already_booked = any(b.get("guest") == self.username and b.get("status", "active") == "active" for b in room.get("bookings", []))
        if already_booked:
            create_styled_button(left_frame, "Close", win.destroy, bg_color=COLOR_BORDER, hover_color="#CBD5E1", fg_color=COLOR_TEXT_MAIN, width=20).pack(side=tk.BOTTOM, pady=5)
        else:
            create_styled_button(left_frame, "Reserve Room", lambda: self.book_room(room, win), bg_color=COLOR_PRIMARY, hover_color=COLOR_PRIMARY_HOVER, width=20, pady=6).pack(side=tk.BOTTOM, pady=5)

        # Image Carousel
        current_view = ["room"]
        view_label = tk.Label(right_frame, text="Room View", font=FONT_SUBTITLE, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN)
        view_label.pack(side=tk.TOP, pady=4)

        img_label = tk.Label(right_frame, bg=COLOR_SURFACE)
        img_label.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        nav_frame = tk.Frame(right_frame, bg=COLOR_SURFACE)
        nav_frame.pack(side=tk.BOTTOM, fill=tk.X, pady=4)

        def update_image():
            path = room_image_path(room["room_number"]) if current_view[0] == "room" else bathroom_image_path(room["room_number"])
            view_label.config(text="Bedroom View" if current_view[0] == "room" else "Bathroom View")

            if os.path.exists(path):
                try:
                    img = Image.open(path).resize((ROOM_IMAGE_WIDTH - 30, ROOM_IMAGE_HEIGHT - 40), Image.LANCZOS)
                    photo = ImageTk.PhotoImage(img)
                    img_label.config(image=photo, text="")
                    img_label.image = photo
                    return
                except Exception:
                    pass
            img_label.config(text="[Image Not Available]", image="", fg=COLOR_TEXT_MUTED)

        def switch_image(direction):
            if direction == "left" and current_view[0] == "bathroom":
                current_view[0] = "room"
            elif direction == "right" and current_view[0] == "room":
                bath_path = bathroom_image_path(room["room_number"])
                if bath_path and os.path.exists(bath_path):
                    current_view[0] = "bathroom"
                else:
                    messagebox.showinfo("Info", "Bathroom image not available for this room.")
                    return
            update_image()

        create_styled_button(nav_frame, "◀ Bedroom", lambda: switch_image("left"), bg_color="#F1F5F9", hover_color=COLOR_BORDER, fg_color=COLOR_TEXT_MAIN, font=FONT_SMALL).pack(side=tk.LEFT, padx=10)
        create_styled_button(nav_frame, "Bathroom ▶", lambda: switch_image("right"), bg_color="#F1F5F9", hover_color=COLOR_BORDER, fg_color=COLOR_TEXT_MAIN, font=FONT_SMALL).pack(side=tk.RIGHT, padx=10)

        update_image()

    def book_room(self, room, parent_win):
        booking_win = tk.Toplevel(parent_win)
        booking_win.title(f"Book Room {room['room_number']}")
        booking_win.geometry("400x640")
        booking_win.configure(bg=COLOR_SURFACE)
        booking_win.resizable(False, False)

        earliest_checkin = get_earliest_available_checkin(room)
        next_booking = get_next_conflict_after(room, earliest_checkin)
        max_in_date = (next_booking - timedelta(days=1)) if next_booking and next_booking > (earliest_checkin + timedelta(days=1)) else None

        tk.Label(booking_win, text=f"Reserve Room {room['room_number']}", font=FONT_TITLE, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack(pady=(15, 2))
        tk.Label(booking_win, text="Select your arrival and departure dates", font=FONT_SMALL, bg=COLOR_SURFACE, fg=COLOR_TEXT_MUTED).pack(pady=(0, 10))

        tk.Label(booking_win, text="Check-in Date", font=FONT_BODY_BOLD, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack(anchor="w", padx=30)
        cal_in = Calendar(booking_win, selectmode='day', date_pattern="yyyy-mm-dd", mindate=earliest_checkin, maxdate=max_in_date)
        cal_in.pack(pady=(2, 8))

        tk.Label(booking_win, text="Check-out Date", font=FONT_BODY_BOLD, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack(anchor="w", padx=30)
        cal_out = Calendar(booking_win, selectmode='day', date_pattern="yyyy-mm-dd", mindate=earliest_checkin + timedelta(days=1), maxdate=next_booking)
        cal_out.pack(pady=(2, 8))

        base_rates = {"Single": 100, "Double": 150, "Deluxe": 200, "Executive": 250, "Suite": 300}
        base_rate = base_rates.get(room["room_type"], 100)

        cost_label = tk.Label(booking_win, text="Total Estimated Cost: $0", font=FONT_SUBTITLE, bg=COLOR_SURFACE, fg=COLOR_SUCCESS)
        cost_label.pack(pady=8)

        def update_total():
            try:
                ci = datetime.strptime(cal_in.get_date(), "%Y-%m-%d").date()
                cal_out.configure(mindate=ci + timedelta(days=1))
                co = datetime.strptime(cal_out.get_date(), "%Y-%m-%d").date()
                cost = compute_rate(ci, co, base_rate)
                cost_label.config(text=f"Total Estimated Cost: ${cost}")
            except Exception:
                cost_label.config(text="Total Estimated Cost: $0")

        cal_in.bind("<<CalendarSelected>>", lambda e: update_total())
        cal_out.bind("<<CalendarSelected>>", lambda e: update_total())
        update_total()

        def confirm_booking():
            try:
                ci = datetime.strptime(cal_in.get_date(), "%Y-%m-%d").date()
                co = datetime.strptime(cal_out.get_date(), "%Y-%m-%d").date()
                if co <= ci:
                    messagebox.showerror("Error", "Checkout date must be after check-in date.")
                    return
            except Exception:
                messagebox.showerror("Error", "Invalid dates selected.")
                return

            if room.get("status") == "Unavailable":
                messagebox.showerror("Error", "This room is currently under maintenance.")
                return

            if check_booking_conflict(room, ci, co):
                messagebox.showerror("Error", "Selected dates conflict with an existing reservation.")
                return

            cost = compute_rate(ci, co, base_rate)
            new_booking = {
                "booking_id": uuid.uuid4().hex,
                "guest": self.username,
                "checkin_date": str(ci),
                "checkout_date": str(co),
                "calculated_rate": cost,
                "payment_status": "Pending",
                "status": "active"
            }
            room.setdefault("bookings", []).append(new_booking)
            update_bookings(self.rooms)
            self.save_rooms_data()

            add_log_entry(f"Booking: Room {room['room_number']} reserved by {self.username} ({ci} to {co}) for ${cost}.")
            messagebox.showinfo("Success", f"Room {room['room_number']} booked successfully!")
            self.populate_rooms()
            self.populate_my_bookings()
            booking_win.destroy()
            parent_win.destroy()

        create_styled_button(booking_win, "Confirm & Reserve", confirm_booking, bg_color=COLOR_SUCCESS, hover_color=COLOR_SUCCESS_HOVER, width=24, pady=8).pack(pady=10)


# ---------------- Admin Interface ----------------

class AdminInterface(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Hotel Management - Staff Admin Console")
        self.geometry(f"{MAIN_WINDOW_WIDTH}x{MAIN_WINDOW_HEIGHT}")
        self.configure(bg=COLOR_BG)
        self.file_name = ROOMS_FILE
        self.rooms = self.load_rooms_data()
        apply_global_styles()
        self.create_widgets()

    def load_rooms_data(self):
        if os.path.exists(self.file_name):
            try:
                with open(self.file_name, "r") as f:
                    rooms = json.load(f)
            except Exception:
                rooms = default_rooms_data
        else:
            rooms = default_rooms_data

        if update_bookings(rooms):
            self.save_rooms_data(rooms)
        return rooms

    def save_rooms_data(self, rooms=None):
        if rooms is None:
            rooms = self.rooms
        try:
            with open(self.file_name, "w") as f:
                json.dump(rooms, f, indent=4)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save room data: {e}")

    def create_widgets(self):
        # Header banner
        header = tk.Frame(self, bg=COLOR_SURFACE, height=60, highlightbackground=COLOR_BORDER, highlightthickness=1)
        header.pack(fill=tk.X, side=tk.TOP)
        header.pack_propagate(False)

        tk.Label(header, text="⚙️ Staff Administration Dashboard", font=FONT_TITLE, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack(side=tk.LEFT, padx=20)
        create_styled_button(header, "🔄 Refresh Data", self.refresh_all, bg_color="#F1F5F9", hover_color=COLOR_BORDER, fg_color=COLOR_TEXT_MAIN, font=FONT_SMALL).pack(side=tk.RIGHT, padx=20)

        # Tabbed workspace
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(expand=True, fill="both", padx=20, pady=15)

        self.dash_frame = tk.Frame(self.notebook, bg=COLOR_BG)
        self.notebook.add(self.dash_frame, text="Overview")
        self.populate_dashboard(self.dash_frame)

        self.room_mgmt_frame = tk.Frame(self.notebook, bg=COLOR_BG)
        self.notebook.add(self.room_mgmt_frame, text="Rooms")
        self.populate_room_management(self.room_mgmt_frame)

        self.booking_frame = tk.Frame(self.notebook, bg=COLOR_BG)
        self.notebook.add(self.booking_frame, text="Reservations")
        self.populate_booking_management(self.booking_frame)

        self.housekeeping_frame = tk.Frame(self.notebook, bg=COLOR_BG)
        self.notebook.add(self.housekeeping_frame, text="Housekeeping")
        self.populate_housekeeping(self.housekeeping_frame)

        self.billing_frame = tk.Frame(self.notebook, bg=COLOR_BG)
        self.notebook.add(self.billing_frame, text="Billing")
        self.populate_billing(self.billing_frame)

        self.image_mgmt_frame = tk.Frame(self.notebook, bg=COLOR_BG)
        self.notebook.add(self.image_mgmt_frame, text="Assets & Images")
        self.populate_image_management(self.image_mgmt_frame)

        self.reports_frame = tk.Frame(self.notebook, bg=COLOR_BG)
        self.notebook.add(self.reports_frame, text="Audit Logs")
        self.populate_reports(self.reports_frame)

    def refresh_all(self):
        self.rooms = self.load_rooms_data()
        self.populate_dashboard(self.dash_frame)
        self.populate_room_management(self.room_mgmt_frame)
        self.populate_booking_management(self.booking_frame)
        self.populate_housekeeping(self.housekeeping_frame)
        self.populate_billing(self.billing_frame)
        self.populate_reports(self.reports_frame)
        self.populate_image_management(self.image_mgmt_frame)

    def populate_dashboard(self, frame):
        for widget in frame.winfo_children():
            widget.destroy()

        total_rooms = len(self.rooms)
        available = sum(1 for r in self.rooms if r.get("status") == "available")
        occupied = sum(1 for r in self.rooms if r.get("status") == "occupied")
        under_maint = sum(1 for r in self.rooms if r.get("status") == "Unavailable")
        revenue = sum(b.get("calculated_rate", 0) for r in self.rooms for b in r.get("bookings", []) if b.get("payment_status") == "Paid")
        pending_rev = sum(b.get("calculated_rate", 0) for r in self.rooms for b in r.get("bookings", []) if b.get("payment_status") == "Pending")

        card_container = tk.Frame(frame, bg=COLOR_BG)
        card_container.pack(pady=20, fill=tk.BOTH)

        stats = [
            ("Total Inventory", total_rooms, "#3B82F6", "🏨"),
            ("Available Rooms", available, "#10B981", "✅"),
            ("Occupied Rooms", occupied, "#F59E0B", "🔑"),
            ("Maintenance", under_maint, "#EF4444", "🛠️"),
            ("Revenue Collected", f"${revenue}", "#059669", "💵"),
            ("Pending Payments", f"${pending_rev}", "#64748B", "⏳")
        ]

        for idx, (label, val, accent, icon) in enumerate(stats):
            box = tk.Frame(card_container, bg=COLOR_SURFACE, highlightbackground=COLOR_BORDER, highlightthickness=1, padx=20, pady=16)
            box.grid(row=idx // 3, column=idx % 3, padx=12, pady=12, sticky="nsew")
            card_container.grid_columnconfigure(idx % 3, weight=1)

            top = tk.Frame(box, bg=COLOR_SURFACE)
            top.pack(fill=tk.X)
            tk.Label(top, text=icon, font=("Segoe UI Emoji", 14), bg=COLOR_SURFACE).pack(side=tk.LEFT)
            tk.Label(top, text=label, font=FONT_BODY_BOLD, fg=COLOR_TEXT_MUTED, bg=COLOR_SURFACE).pack(side=tk.LEFT, padx=6)

            tk.Label(box, text=str(val), font=FONT_CARD_NUM, fg=accent, bg=COLOR_SURFACE).pack(anchor="w", pady=(10, 0))

    def populate_room_management(self, frame):
        for widget in frame.winfo_children():
            widget.destroy()

        card = tk.Frame(frame, bg=COLOR_SURFACE, highlightbackground=COLOR_BORDER, highlightthickness=1)
        card.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        header_bar = tk.Frame(card, bg=COLOR_SURFACE)
        header_bar.pack(fill=tk.X, padx=15, pady=(15, 5))
        tk.Label(header_bar, text="Room Inventory Directory", font=FONT_SUBTITLE, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack(side=tk.LEFT)

        columns = ("Room", "Type", "Status")
        tree = ttk.Treeview(card, columns=columns, show="headings", height=12)
        for col in columns:
            tree.heading(col, text=col, command=lambda c=col: sort_column(tree, c, False))
            tree.column(col, width=150, anchor="center")
        tree.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)

        for room in self.rooms:
            tree.insert("", "end", values=(room["room_number"], room["room_type"], room.get("status", "available").capitalize()))

        btn_frame = tk.Frame(card, bg=COLOR_SURFACE)
        btn_frame.pack(fill=tk.X, padx=15, pady=(0, 15))

        def add_room():
            add_win = tk.Toplevel(self)
            add_win.title("Add New Room")
            add_win.geometry("340x540")
            add_win.configure(bg=COLOR_SURFACE)

            tk.Label(add_win, text="Create Room Record", font=FONT_TITLE, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack(pady=(15, 10))

            f_frame = tk.Frame(add_win, bg=COLOR_SURFACE)
            f_frame.pack(fill=tk.X, padx=25)

            fields = ["Room Number", "Room Type", "Area", "View Type", "Bed Type", "AC (Yes/No)", "Rate Plan"]
            entries = {}
            for f in fields:
                tk.Label(f_frame, text=f, font=FONT_SMALL, bg=COLOR_SURFACE, fg=COLOR_TEXT_MUTED).pack(anchor="w")
                ent = tk.Entry(f_frame, font=FONT_BODY, bg="#F8FAFC", relief="flat", highlightthickness=1, highlightbackground=COLOR_BORDER)
                ent.pack(fill=tk.X, pady=(2, 8), ipady=3)
                entries[f] = ent

            def submit():
                num_str = entries["Room Number"].get().strip()
                if not num_str.isdigit():
                    messagebox.showerror("Error", "Room number must be an integer (e.g., 106).")
                    return
                room_num = int(num_str)
                if any(str(r["room_number"]) == str(room_num) for r in self.rooms):
                    messagebox.showerror("Error", f"Room {room_num} already exists.")
                    return

                new_room = {
                    "room_number": room_num,
                    "room_type": entries["Room Type"].get().strip() or "Single",
                    "area": entries["Area"].get().strip() or "250 sq. ft.",
                    "view_type": entries["View Type"].get().strip() or "City View",
                    "bed_type": entries["Bed Type"].get().strip() or "King",
                    "ac": entries["AC (Yes/No)"].get().strip().lower() == "yes",
                    "features": ["Closet"],
                    "equipment": ["TV"],
                    "rate_plan": entries["Rate Plan"].get().strip() or "Room Only",
                    "special_features": [],
                    "customization": [],
                    "status": "available",
                    "bookings": [],
                    "cleaning_status": "Cleaned"
                }
                self.rooms.append(new_room)
                self.save_rooms_data()
                add_win.destroy()
                self.refresh_all()

            create_styled_button(add_win, "Save Room", submit, bg_color=COLOR_SUCCESS, hover_color=COLOR_SUCCESS_HOVER, width=20, pady=6).pack(pady=10)

        create_styled_button(btn_frame, "➕ Add Room", add_room, bg_color=COLOR_SUCCESS, hover_color=COLOR_SUCCESS_HOVER).pack(side=tk.LEFT, padx=(0, 8))

        def remove_room():
            selected = tree.selection()
            if not selected:
                messagebox.showerror("Error", "Select a room first.")
                return
            room_num = tree.item(selected[0])["values"][0]
            self.rooms = [r for r in self.rooms if str(r["room_number"]) != str(room_num)]
            self.save_rooms_data()
            self.refresh_all()

        create_styled_button(btn_frame, "🗑 Remove Room", remove_room, bg_color=COLOR_DANGER, hover_color=COLOR_DANGER_HOVER).pack(side=tk.LEFT, padx=8)

        def toggle_maintenance(set_maint=True):
            selected = tree.selection()
            if not selected:
                messagebox.showerror("Error", "Select a room first.")
                return
            room_num = tree.item(selected[0])["values"][0]
            for r in self.rooms:
                if str(r["room_number"]) == str(room_num):
                    if set_maint and room_is_occupied(r):
                        messagebox.showerror("Error", "Cannot set maintenance: Room is currently occupied.")
                        return
                    r["status"] = "Unavailable" if set_maint else "available"
                    r["cleaning_status"] = "Pending" if set_maint else "Cleaned"
                    break
            self.save_rooms_data()
            self.refresh_all()

        create_styled_button(btn_frame, "🛠 Mark Maintenance", lambda: toggle_maintenance(True), bg_color=COLOR_WARNING, hover_color=COLOR_WARNING_HOVER).pack(side=tk.RIGHT, padx=(8, 0))
        create_styled_button(btn_frame, "✅ Clear Maintenance", lambda: toggle_maintenance(False), bg_color=COLOR_INFO, hover_color=COLOR_INFO_HOVER).pack(side=tk.RIGHT)

    def populate_booking_management(self, frame):
        for widget in frame.winfo_children():
            widget.destroy()

        card = tk.Frame(frame, bg=COLOR_SURFACE, highlightbackground=COLOR_BORDER, highlightthickness=1)
        card.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        header_bar = tk.Frame(card, bg=COLOR_SURFACE)
        header_bar.pack(fill=tk.X, padx=15, pady=(15, 5))
        tk.Label(header_bar, text="Active Reservations", font=FONT_SUBTITLE, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack(side=tk.LEFT)

        columns = ("Room", "Type", "Guest", "Check-in", "Checkout", "Rate")
        tree = ttk.Treeview(card, columns=columns, show="headings", height=12)
        for col in columns:
            tree.heading(col, text=col, command=lambda c=col: sort_column(tree, c, False))
            tree.column(col, width=120, anchor="center")
        tree.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)

        for room in self.rooms:
            for b in room.get("bookings", []):
                if b.get("status", "active") == "active":
                    tree.insert("", "end", iid=b.get("booking_id"), values=(
                        room["room_number"], room["room_type"], b.get("guest", "N/A"),
                        b.get("checkin_date", "N/A"), b.get("checkout_date", "N/A"), f"${b.get('calculated_rate', 0)}"
                    ))

        btn_bar = tk.Frame(card, bg=COLOR_SURFACE)
        btn_bar.pack(fill=tk.X, padx=15, pady=(0, 15))

        def force_checkout():
            selected = tree.selection()
            if not selected:
                messagebox.showerror("Error", "Select a reservation.")
                return
            booking_id = selected[0]
            vals = tree.item(booking_id)["values"]
            room_num, guest = vals[0], vals[2]

            for room in self.rooms:
                if str(room["room_number"]) == str(room_num):
                    new_bookings = []
                    for b in room.get("bookings", []):
                        if b.get("booking_id") == booking_id and b.get("status", "active") == "active":
                            try:
                                ci = datetime.strptime(b["checkin_date"], "%Y-%m-%d").date()
                            except Exception:
                                ci = date.today()
                            if date.today() < ci:
                                add_log_entry(f"Admin Force Checkout: Room {room_num} for {guest} canceled before check-in.")
                            else:
                                b["status"] = "force_checked_out"
                                add_log_entry(f"Admin Force Checkout: Room {room_num} for {guest} marked checked out.")
                                new_bookings.append(b)
                        else:
                            new_bookings.append(b)
                    room["bookings"] = new_bookings
                    break
            self.save_rooms_data()
            self.refresh_all()

        create_styled_button(btn_bar, "Force Checkout Reservation", force_checkout, bg_color=COLOR_DANGER, hover_color=COLOR_DANGER_HOVER).pack(side=tk.RIGHT)

    def populate_housekeeping(self, frame):
        for widget in frame.winfo_children():
            widget.destroy()

        card = tk.Frame(frame, bg=COLOR_SURFACE, highlightbackground=COLOR_BORDER, highlightthickness=1)
        card.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        header_bar = tk.Frame(card, bg=COLOR_SURFACE)
        header_bar.pack(fill=tk.X, padx=15, pady=(15, 5))
        tk.Label(header_bar, text="Room Cleaning & Status Monitoring", font=FONT_SUBTITLE, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack(side=tk.LEFT)

        columns = ("Room", "Occupancy Status", "Cleaning Status")
        tree = ttk.Treeview(card, columns=columns, show="headings", height=12)
        for col in columns:
            tree.heading(col, text=col, command=lambda c=col: sort_column(tree, c, False))
            tree.column(col, width=160, anchor="center")
        tree.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)

        for room in self.rooms:
            tree.insert("", "end", values=(room["room_number"], room.get("status", "available").capitalize(), room.get("cleaning_status", "Pending")))

        btn_bar = tk.Frame(card, bg=COLOR_SURFACE)
        btn_bar.pack(fill=tk.X, padx=15, pady=(0, 15))

        def set_cleaning_status(status):
            selected = tree.selection()
            if not selected:
                messagebox.showerror("Error", "Select a room first.")
                return
            room_num = tree.item(selected[0])["values"][0]
            for room in self.rooms:
                if str(room["room_number"]) == str(room_num):
                    room["cleaning_status"] = status
                    break
            self.save_rooms_data()
            self.refresh_all()

        create_styled_button(btn_bar, "Mark Cleaned", lambda: set_cleaning_status("Cleaned"), bg_color=COLOR_SUCCESS, hover_color=COLOR_SUCCESS_HOVER).pack(side=tk.LEFT, padx=(0, 8))
        create_styled_button(btn_bar, "Assign Cleaning (Pending)", lambda: set_cleaning_status("Pending"), bg_color=COLOR_WARNING, hover_color=COLOR_WARNING_HOVER).pack(side=tk.LEFT)

    def populate_billing(self, frame):
        for widget in frame.winfo_children():
            widget.destroy()

        card = tk.Frame(frame, bg=COLOR_SURFACE, highlightbackground=COLOR_BORDER, highlightthickness=1)
        card.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        header_bar = tk.Frame(card, bg=COLOR_SURFACE)
        header_bar.pack(fill=tk.X, padx=15, pady=(15, 5))
        tk.Label(header_bar, text="Invoicing & Accounts", font=FONT_SUBTITLE, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack(side=tk.LEFT)

        columns = ("Room", "Guest", "Amount", "Payment Status")
        tree = ttk.Treeview(card, columns=columns, show="headings", height=12)
        for col in columns:
            tree.heading(col, text=col, command=lambda c=col: sort_column(tree, c, False))
            tree.column(col, width=140, anchor="center")
        tree.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)

        for room in self.rooms:
            for b in room.get("bookings", []):
                tree.insert("", "end", iid=b.get("booking_id"), values=(room["room_number"], b.get("guest", "N/A"), f"${b.get('calculated_rate', 0)}", b.get("payment_status", "Pending")))

        btn_bar = tk.Frame(card, bg=COLOR_SURFACE)
        btn_bar.pack(fill=tk.X, padx=15, pady=(0, 15))

        def generate_invoice():
            selected = tree.selection()
            if not selected:
                messagebox.showerror("Error", "Select an invoice entry.")
                return
            booking_id = selected[0]
            vals = tree.item(booking_id)["values"]
            room_num, guest, amount, status = vals[0], vals[1], vals[2], vals[3]

            inv_win = tk.Toplevel(frame)
            inv_win.title("Invoice Details")
            inv_win.geometry("340x260")
            inv_win.configure(bg=COLOR_SURFACE)

            tk.Label(inv_win, text=f"Invoice Details", font=FONT_TITLE, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack(pady=(15, 5))
            tk.Label(inv_win, text=f"Room {room_num} | Guest: {guest}\nAmount Due: {amount}\nCurrent Status: {status}",
                     font=FONT_BODY, bg=COLOR_SURFACE, fg=COLOR_TEXT_MUTED, justify="center").pack(pady=10)

            def mark_as_paid():
                for room in self.rooms:
                    for b in room.get("bookings", []):
                        if b.get("booking_id") == booking_id and b.get("payment_status") == "Pending":
                            b["payment_status"] = "Paid"
                            add_log_entry(f"Payment Received: Room {room_num} for guest {guest}.")
                self.save_rooms_data()
                inv_win.destroy()
                self.refresh_all()

            if status == "Pending":
                create_styled_button(inv_win, "Mark as Paid", mark_as_paid, bg_color=COLOR_SUCCESS, hover_color=COLOR_SUCCESS_HOVER, width=20, pady=6).pack(pady=10)

        create_styled_button(btn_bar, "📄 View Invoice / Settle Payment", generate_invoice, bg_color=COLOR_PRIMARY, hover_color=COLOR_PRIMARY_HOVER).pack(side=tk.RIGHT)

    def populate_reports(self, frame):
        for widget in frame.winfo_children():
            widget.destroy()

        card = tk.Frame(frame, bg=COLOR_SURFACE, highlightbackground=COLOR_BORDER, highlightthickness=1)
        card.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        header_bar = tk.Frame(card, bg=COLOR_SURFACE)
        header_bar.pack(fill=tk.X, padx=15, pady=(15, 5))
        tk.Label(header_bar, text="System Audit Logs", font=FONT_SUBTITLE, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack(side=tk.LEFT)

        columns = ("Timestamp", "Event")
        tree = ttk.Treeview(card, columns=columns, show="headings", height=13)
        tree.heading("Timestamp", text="Timestamp", command=lambda: sort_column(tree, "Timestamp", False))
        tree.heading("Event", text="Event Log", command=lambda: sort_column(tree, "Event", False))
        tree.column("Timestamp", width=180, anchor="center")
        tree.column("Event", width=620, anchor="w")
        tree.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)

        for entry in load_log_entries():
            tree.insert("", "end", values=(entry.get("timestamp"), entry.get("event")))

        btn_bar = tk.Frame(card, bg=COLOR_SURFACE)
        btn_bar.pack(fill=tk.X, padx=15, pady=(0, 15))
        create_styled_button(btn_bar, "Clear Audit Logs", lambda: [clear_logs(), self.populate_reports(frame)], bg_color=COLOR_DANGER, hover_color=COLOR_DANGER_HOVER).pack(side=tk.RIGHT)

    def _build_image_slots(self):
        slots = {}
        for room in self.rooms:
            rn = room["room_number"]
            slots[f"room_{rn}_photo"] = (f"Room {rn} - Bedroom", room_image_path(rn))
            slots[f"room_{rn}_bathroom"] = (f"Room {rn} - Bathroom", bathroom_image_path(rn))
        slots["special_logo"] = ("Hotel Logo", img_path(LOGO_IMAGE_PATH))
        slots["special_background"] = ("Room Background", img_path(BACKGROUND_IMAGE_PATH))
        for filename, label in FACILITIES_IMAGES:
            slots[f"facility_{filename}"] = (f"Facility - {label}", img_path(filename))
        for filename, label in GALLERY_IMAGES:
            slots[f"gallery_{filename}"] = (f"Gallery - {label}", img_path(filename))
        return slots

    def populate_image_management(self, frame):
        for widget in frame.winfo_children():
            widget.destroy()
        ensure_image_dirs()

        card = tk.Frame(frame, bg=COLOR_SURFACE, highlightbackground=COLOR_BORDER, highlightthickness=1)
        card.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        header_bar = tk.Frame(card, bg=COLOR_SURFACE)
        header_bar.pack(fill=tk.X, padx=15, pady=(15, 5))
        tk.Label(header_bar, text="Asset & Photo Manager", font=FONT_SUBTITLE, bg=COLOR_SURFACE, fg=COLOR_TEXT_MAIN).pack(side=tk.LEFT)

        columns = ("Item", "File", "Status")
        tree = ttk.Treeview(card, columns=columns, show="headings", height=13)
        tree.heading("Item", text="Item")
        tree.column("Item", width=240, anchor="w")
        tree.heading("File", text="File Path")
        tree.column("File", width=340, anchor="w")
        tree.heading("Status", text="Status")
        tree.column("Status", width=90, anchor="center")

        tree.tag_configure("missing", foreground=COLOR_DANGER)
        tree.tag_configure("present", foreground=COLOR_SUCCESS)

        tree.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)

        self._image_slots = {}

        def refresh_tree():
            for item in tree.get_children():
                tree.delete(item)
            self._image_slots = self._build_image_slots()
            for slot_id, (label, path) in self._image_slots.items():
                present = os.path.exists(path)
                status = "Present" if present else "Missing"
                tree.insert("", "end", iid=slot_id, values=(label, path, status), tags=("present" if present else "missing",))

        refresh_tree()

        btn_bar = tk.Frame(card, bg=COLOR_SURFACE)
        btn_bar.pack(fill=tk.X, padx=15, pady=(0, 15))

        def upload_image():
            selected = tree.selection()
            if not selected:
                messagebox.showerror("Error", "Select an image slot first.")
                return
            slot_id = selected[0]
            label, target_path = self._image_slots[slot_id]
            src = filedialog.askopenfilename(
                title=f"Choose Image for {label}",
                filetypes=[("Image files", "*.png *.jpg *.jpeg *.webp"), ("All files", "*.*")]
            )
            if not src:
                return
            try:
                os.makedirs(os.path.dirname(target_path) or ".", exist_ok=True)
                shutil.copy(src, target_path)
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save image: {e}")
                return
            add_log_entry(f"Image Management: '{label}' uploaded.")
            refresh_tree()
            messagebox.showinfo("Success", f"Uploaded image for: {label}")

        def remove_image():
            selected = tree.selection()
            if not selected:
                messagebox.showerror("Error", "Select an image slot first.")
                return
            slot_id = selected[0]
            label, target_path = self._image_slots[slot_id]
            if not os.path.exists(target_path):
                messagebox.showinfo("Info", "Image is already missing.")
                return
            if messagebox.askyesno("Confirm", f"Remove image for '{label}'?"):
                try:
                    os.remove(target_path)
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to remove image: {e}")
                    return
                add_log_entry(f"Image Management: '{label}' removed.")
                refresh_tree()

        create_styled_button(btn_bar, "Upload / Replace", upload_image, bg_color=COLOR_SUCCESS, hover_color=COLOR_SUCCESS_HOVER).pack(side=tk.LEFT, padx=(0, 8))
        create_styled_button(btn_bar, "Delete Asset", remove_image, bg_color=COLOR_DANGER, hover_color=COLOR_DANGER_HOVER).pack(side=tk.LEFT)


# ---------------- Main Entry Point ----------------

if __name__ == "__main__":
    ensure_image_dirs()
    app = LoginWindow()
    app.mainloop()