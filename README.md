# Hotel Management System

A desktop-based **Hotel Management System** built with **Python, Tkinter, and Pillow**, providing separate workflows for hotel guests and staff administrators.

## Features

### Guest Portal

* Browse available rooms with pricing, specifications, and amenities
* View bedroom and bathroom images
* Make reservations using a calendar-based booking system
* Automatic reservation conflict detection
* View, cancel, and manage bookings
* Browse hotel amenities including pools, gym, spa, restaurant, and conference halls

### Staff / Admin Panel

* Dashboard with occupancy, room availability, maintenance, revenue, and pending balance statistics
* Add, remove, and manage room inventory
* Manage reservations and guest checkouts
* Track housekeeping and room cleaning status
* Generate invoices and record payments
* Upload, replace, and delete room and facility images
* Maintain chronological audit logs of system activities

## Tech Stack

* **Python 3.8+**
* **Tkinter** — Desktop GUI
* **Pillow** — Image handling and rendering
* **tkcalendar** — Calendar and date selection
* **JSON** — Local persistent data storage
* **SHA-256** — Password hashing

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/ryujin700/Hotel_Management.git
cd Hotel_Management
```

### 2. Create a Virtual Environment

**Windows:**

```bash
python -m venv venv
.\venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install Pillow tkcalendar
```

For Linux/Ubuntu, install Tkinter if it is not already available:

```bash
sudo apt install python3-tk
```

### 4. Run the Application

```bash
python main.py
```

## Default Credentials

| Role                 | Username                         | Password                |
| -------------------- | -------------------------------- | ----------------------- |
| **Staff / Admin**    | `staff`                          | `staff123`              |
| **Guest / Customer** | Register through the application | Set during registration |

## Security

User passwords are hashed using **SHA-256** before being stored. Plaintext passwords are never stored.

> For production applications, a password-specific hashing algorithm such as Argon2, bcrypt, or scrypt is recommended.

## Data Storage

The application uses local JSON files for persistent storage, including:

* User accounts
* Room information
* Reservations
* Payments and billing data
* Housekeeping status
* Audit logs
* Room and facility assets
