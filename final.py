import tkinter as tk
from tkinter import messagebox, simpledialog
import os
import webbrowser
import urllib.request
import urllib.parse
import json


# =========================================================
# COLORS
# =========================================================

BG = "#180608"        # Main background - dark red
CARD = "#2A0B0F"      # Cards / boxes - dark red
RED = "#EF4444"       # SOS button
DARK_RED = "#991B1B"  # Dark red
GREEN = "#22C55E"
BLUE = "#0EA5E9"
PURPLE = "#8B5CF6"
WHATSAPP = "#25D366"
WHITE = "#FFFFFF"
LIGHT = "#FECACA"      # Light red text
YELLOW = "#FACC15"
# =========================================================
# CONTACT FILE
# =========================================================

CONTACT_FILE = "contacts.txt"

contacts_list = []


# =========================================================
# LOAD SAVED CONTACTS
# =========================================================

if os.path.exists(CONTACT_FILE):

    with open(CONTACT_FILE, "r") as file:

        for line in file:

            line = line.strip()

            if line:

                data = line.split("|")

                if len(data) == 2:

                    contacts_list.append(
                        [data[0], data[1]]
                    )


# =========================================================
# SAVE ALL CONTACTS
# =========================================================

def save_contacts():

    with open(CONTACT_FILE, "w") as file:

        for contact in contacts_list:

            name = contact[0]
            phone = contact[1]

            file.write(
                name + "|" + phone + "\n"
            )


# =========================================================
# GET APPROXIMATE LOCATION
# =========================================================

def get_location():

    try:

        url = "https://ipinfo.io/json"

        response = urllib.request.urlopen(
            url,
            timeout=5
        )

        data = json.loads(
            response.read().decode()
        )

        if "loc" in data:

            latitude, longitude = data["loc"].split(",")

            return latitude, longitude

    except Exception:

        pass

    return None, None


# =========================================================
# CREATE GOOGLE MAPS LINK
# =========================================================

def get_map_link():

    latitude, longitude = get_location()

    if latitude is None:

        return None

    return (
        "https://www.google.com/maps?q="
        + latitude
        + ","
        + longitude
    )


# =========================================================
# CREATE EMERGENCY MESSAGE
# =========================================================

def create_emergency_message():

    map_link = get_map_link()

    if map_link:

        message = (
            "🚨 EMERGENCY ALERT 🚨\n\n"
            "I need help. Please contact me immediately.\n\n"
            "📍 My approximate location:\n"
            + map_link
            + "\n\n"
            "Sent from SOS Safe Emergency Assistance."
        )

    else:

        message = (
            "🚨 EMERGENCY ALERT 🚨\n\n"
            "I need help. Please contact me immediately.\n\n"
            "📍 My location could not be detected.\n\n"
            "Sent from SOS Safe Emergency Assistance."
        )

    return message


# =========================================================
# SEND WHATSAPP MESSAGE TO ONE CONTACT
# =========================================================

def send_whatsapp(contact):

    name = contact[0]
    phone = contact[1]

    message = create_emergency_message()

    # Remove spaces and special characters from phone
    phone_clean = ""

    for character in phone:

        if character.isdigit():

            phone_clean += character

    # If Indian number has 10 digits, add +91
    if len(phone_clean) == 10:

        phone_clean = "91" + phone_clean

    encoded_message = urllib.parse.quote(
        message
    )

    whatsapp_link = (
        "https://wa.me/"
        + phone_clean
        + "?text="
        + encoded_message
    )

    webbrowser.open(
        whatsapp_link
    )

    messagebox.showinfo(
        "WhatsApp Opened",
        "WhatsApp has been opened for:\n\n"
        + name
        + "\n\n"
        "The emergency message is already prepared.\n"
        "Press Send in WhatsApp."
    )


# =========================================================
# SEND ALERT TO ALL CONTACTS
# =========================================================

def send_alert_to_contacts():

    if len(contacts_list) == 0:

        messagebox.showwarning(
            "No Contacts",
            "Please add at least one emergency contact first."
        )

        return

    answer = messagebox.askyesno(
        "🚨 Send Emergency Alert",
        "Send the emergency alert to your saved contacts?"
    )

    if not answer:

        return

    # Open WhatsApp for the first contact
    send_whatsapp(contacts_list[0])


# =========================================================
# ACTIVATE SOS
# =========================================================

def activate_sos():

    answer = messagebox.askyesno(
        "🚨 SOS Confirmation",
        "Are you sure you want to activate SOS?"
    )

    if not answer:

        return

    # Change status
    status.config(
        text="● SOS ACTIVATED",
        fg=RED
    )

    # Create message
    message = create_emergency_message()

    # Show emergency screen
    result = messagebox.askyesno(
        "🚨 SOS ACTIVATED",
        "SOS has been activated!\n\n"
        "Your emergency message has been prepared.\n\n"
        "Do you want to send it to your emergency contact?"
    )

    if result:

        send_alert_to_contacts()


# =========================================================
# EMERGENCY CALL 112
# =========================================================

def emergency_call():

    answer = messagebox.askyesno(
        "📞 Emergency Call 112",
        "You are about to contact Emergency Services (112).\n\n"
        "Only continue if this is a real emergency.\n\n"
        "Continue?"
    )

    if not answer:

        return

    try:

        webbrowser.open(
            "tel:112"
        )

    except Exception:

        messagebox.showinfo(
            "Call 112",
            "Please call 112 manually from your phone."
        )


# =========================================================
# SHOW LOCATION
# =========================================================

def show_location():

    map_link = get_map_link()

    if map_link is None:

        messagebox.showerror(
            "Location Error",
            "Could not detect your location.\n\n"
            "Please check your internet connection."
        )

        return

    latitude, longitude = get_location()

    answer = messagebox.askyesno(
        "📍 My Location",
        "Your approximate location is:\n\n"
        "Latitude: " + latitude + "\n"
        "Longitude: " + longitude + "\n\n"
        "Open in Google Maps?"
    )

    if answer:

        webbrowser.open(
            map_link
        )


# =========================================================
# SHOW EMERGENCY MESSAGE
# =========================================================

def show_message():

    message = create_emergency_message()

    messagebox.showinfo(
        "💬 Emergency Message",
        message
    )


# =========================================================
# ADD CONTACT
# =========================================================

def add_contact():

    name = simpledialog.askstring(
        "Add Emergency Contact",
        "Enter contact name:"
    )

    if not name:

        return

    phone = simpledialog.askstring(
        "Add Emergency Contact",
        "Enter phone number:"
    )

    if not phone:

        return

    # Check duplicate number
    for contact in contacts_list:

        if contact[1] == phone:

            messagebox.showwarning(
                "Already Exists",
                "This phone number is already saved."
            )

            return

    # Add contact
    contacts_list.append(
        [name, phone]
    )

    # Save
    save_contacts()

    # Update screen
    update_contacts()

    messagebox.showinfo(
        "Contact Saved",
        name + " has been added successfully!"
    )


# =========================================================
# DELETE CONTACT
# =========================================================

def delete_contact():

    if len(contacts_list) == 0:

        messagebox.showinfo(
            "No Contacts",
            "There are no contacts to delete."
        )

        return

    names = ""

    for i, contact in enumerate(
        contacts_list,
        start=1
    ):

        names += (
            str(i)
            + ". "
            + contact[0]
            + " - "
            + contact[1]
            + "\n"
        )

    choice = simpledialog.askinteger(
        "Delete Contact",
        "Enter the number of the contact to delete:\n\n"
        + names
    )

    if choice is None:

        return

    if choice < 1 or choice > len(contacts_list):

        messagebox.showerror(
            "Invalid Choice",
            "Please enter a valid contact number."
        )

        return

    deleted_name = contacts_list[
        choice - 1
    ][0]

    del contacts_list[
        choice - 1
    ]

    save_contacts()

    update_contacts()

    messagebox.showinfo(
        "Contact Deleted",
        deleted_name + " has been deleted."
    )


# =========================================================
# DISPLAY CONTACTS
# =========================================================

def update_contacts():

    for widget in contacts_frame.winfo_children():

        widget.destroy()

    if len(contacts_list) == 0:

        empty = tk.Label(
            contacts_frame,
            text="No emergency contacts added",
            font=("Arial", 11),
            bg=CARD,
            fg=LIGHT
        )

        empty.pack()

        return

    for number, contact in enumerate(
        contacts_list,
        start=1
    ):

        name = contact[0]
        phone = contact[1]

        row = tk.Frame(
            contacts_frame,
            bg=CARD
        )

        row.pack(
            fill="x",
            pady=5
        )

        label = tk.Label(
            row,
            text=(
                "👤 "
                + str(number)
                + ". "
                + name
                + "    📞 "
                + phone
            ),
            font=("Arial", 10, "bold"),
            bg=CARD,
            fg=WHITE,
            anchor="w"
        )

        label.pack(
            side="left",
            fill="x",
            expand=True
        )

        send_button = tk.Button(
            row,
            text="Send",
            font=("Arial", 9, "bold"),
            bg=WHATSAPP,
            fg=WHITE,
            relief="flat",
            cursor="hand2",
            command=lambda c=contact:
                send_whatsapp(c)
        )

        send_button.pack(
            side="right"
        )


# =========================================================
# MAIN WINDOW
# =========================================================

root = tk.Tk()

root.title("SOS Safe - Emergency Assistance")

root.geometry("700x700")

root.configure(
    bg=BG
)

root.resizable(True, True)

# =========================================================
# HEADER
# =========================================================

title = tk.Label(
    root,
    text="🚨 SOS SAFE",
    font=("Arial", 30, "bold"),
    bg=BG,
    fg=RED
)

title.pack(
    pady=(20, 2)
)


subtitle = tk.Label(
    root,
    text="Emergency Assistance System",
    font=("Arial", 13),
    bg=BG,
    fg=LIGHT
)

subtitle.pack()


# =========================================================
# SOS CARD
# =========================================================

main_card = tk.Frame(
    root,
    bg=CARD,
    padx=25,
    pady=20
)

main_card.pack(
    padx=25,
    pady=15,
    fill="x"
)


question = tk.Label(
    main_card,
    text="Are you in an emergency?",
    font=("Arial", 18, "bold"),
    bg=CARD,
    fg=WHITE
)

question.pack(
    pady=(5, 12)
)



# =========================================================
# CIRCULAR SOS BUTTON
# =========================================================

sos_canvas = tk.Canvas(
    main_card,
    width=190,
    height=190,
    bg=CARD,
    highlightthickness=0
)

sos_canvas.pack(pady=5)

# Outer ring
sos_canvas.create_oval(
    8, 8, 182, 182,
    fill=DARK_RED,
    outline="",
)

# Main SOS circle
sos_canvas.create_oval(
    18, 18, 172, 172,
    fill=RED,
    outline="",
)

# SOS text
sos_canvas.create_text(
    95, 85,
    text="🚨",
    font=("Arial", 28),
    fill=WHITE
)

sos_canvas.create_text(
    95, 120,
    text="SOS",
    font=("Arial", 25, "bold"),
    fill=WHITE
)

# Make the whole circle clickable
sos_canvas.bind(
    "<Button-1>",
    lambda event: activate_sos()
)

# Mouse hover effect
def sos_hover(event):
    sos_canvas.itemconfig(
        2,
        fill="#F87171"
    )

def sos_leave(event):
    sos_canvas.itemconfig(
        2,
        fill=RED
    )

sos_canvas.bind(
    "<Enter>",
    sos_hover
)

sos_canvas.bind(
    "<Leave>",
    sos_leave
)

instruction = tk.Label(
    main_card,
    text="Tap to activate emergency assistance",
    font=("Arial", 10),
    bg=CARD,
    fg=LIGHT
)

instruction.pack(
    pady=8
)


# =========================================================
# STATUS
# =========================================================

status = tk.Label(
    main_card,
    text="● SOS READY",
    font=("Arial", 12, "bold"),
    bg=CARD,
    fg=GREEN
)

status.pack()


# =========================================================
# QUICK ACTIONS
# =========================================================

heading = tk.Label(
    root,
    text="QUICK ACTIONS",
    font=("Arial", 12, "bold"),
    bg=BG,
    fg=LIGHT
)

heading.pack(
    pady=(5, 8)
)


actions = tk.Frame(
    root,
    bg=BG
)

actions.pack()


# =========================================================
# 112 CALL BUTTON
# =========================================================

call_button = tk.Button(
    actions,
    text="📞\nEmergency Call\n112",
    font=("Arial", 10, "bold"),
    width=16,
    height=3,
    bg=DARK_RED,
    fg=WHITE,
    activebackground="#7F1D1D",
    relief="flat",
    cursor="hand2",
    command=emergency_call
)

call_button.grid(
    row=0,
    column=0,
    padx=5
)


# =========================================================
# LOCATION BUTTON
# =========================================================

location_button = tk.Button(
    actions,
    text="📍\nMy Location",
    font=("Arial", 10, "bold"),
    width=16,
    height=3,
    bg=BLUE,
    fg=WHITE,
    activebackground="#0369A1",
    relief="flat",
    cursor="hand2",
    command=show_location
)

location_button.grid(
    row=0,
    column=1,
    padx=5
)


# =========================================================
# EMERGENCY MESSAGE
# =========================================================

message_button = tk.Button(
    root,
    text="💬  Emergency Message",
    font=("Arial", 11, "bold"),
    width=35,
    height=2,
    bg=PURPLE,
    fg=WHITE,
    activebackground="#6D28D9",
    relief="flat",
    cursor="hand2",
    command=show_message
)

message_button.pack(
    pady=12
)


# =========================================================
# CONTACT HEADING
# =========================================================

contact_heading = tk.Label(
    root,
    text="👥 EMERGENCY CONTACTS",
    font=("Arial", 12, "bold"),
    bg=BG,
    fg=LIGHT
)

contact_heading.pack(
    pady=(5, 5)
)


# =========================================================
# CONTACT FRAME
# =========================================================

contacts_frame = tk.Frame(
    root,
    bg=CARD,
    padx=15,
    pady=10
)

contacts_frame.pack(
    padx=25,
    fill="x"
)


update_contacts()


# =========================================================
# CONTACT BUTTONS
# =========================================================

buttons_frame = tk.Frame(
    root,
    bg=BG
)

buttons_frame.pack(
    pady=12
)


add_button = tk.Button(
    buttons_frame,
    text="＋ Add Contact",
    font=("Arial", 10, "bold"),
    width=18,
    height=2,
    bg=GREEN,
    fg=WHITE,
    activebackground="#15803D",
    relief="flat",
    cursor="hand2",
    command=add_contact
)

add_button.grid(
    row=0,
    column=0,
    padx=5
)


delete_button = tk.Button(
    buttons_frame,
    text="🗑 Delete Contact",
    font=("Arial", 10, "bold"),
    width=18,
    height=2,
    bg="#475569",
    fg=WHITE,
    activebackground="#334155",
    relief="flat",
    cursor="hand2",
    command=delete_contact
)

delete_button.grid(
    row=0,
    column=1,
    padx=5
)


# =========================================================
# FOOTER
# =========================================================

footer = tk.Label(
    root,
    text="Your safety matters. ❤️",
    font=("Arial", 10, "bold"),
    bg=BG,
    fg=YELLOW
)

footer.pack(
    pady=5
)


# =========================================================
# START APPLICATION
# =========================================================

root.mainloop()
