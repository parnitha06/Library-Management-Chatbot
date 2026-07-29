import tkinter as tk
from tkinter import scrolledtext
from PIL import Image, ImageTk
import json
import random
import joblib

# Load the trained model
model = joblib.load("model.pkl")

# Load intents
with open("intents.json", "r") as file:
    data = json.load(file)


def send_message():

    user_input = entry.get().strip()

    if user_input == "":
        return

    # Display user message
    chat_area.insert(tk.END, "You: " + user_input + "\n")

    # Exit condition
    if user_input.lower() == "quit":
        chat_area.insert(
            tk.END,
            "Bot: Thank you for using the Library Management Chatbot!\n"
            "Bot: Have a great day!\n\n"
        )
        entry.delete(0, tk.END)
        return

    # Predict intent
    predicted_tag = model.predict([user_input])[0]

    # Find matching response
    for intent in data["intents"]:
        if intent["tag"] == predicted_tag:
            response = random.choice(intent["responses"])

            chat_area.insert(
                tk.END,
                "Bot: " + response + "\n\n"
            )
            break

    # Auto-scroll
    chat_area.yview(tk.END)

    # Clear input field
    entry.delete(0, tk.END)


# Create main window
root = tk.Tk()
root.title("LibBot - Library Management Chatbot")
root.geometry("650x600")

# ----------------- LOGO -----------------

# Load and resize logo
image = Image.open("logo.png")
image = image.resize((120, 120))

logo = ImageTk.PhotoImage(image)

logo_label = tk.Label(root, image=logo)
logo_label.pack(pady=10)

# ----------------- TITLE -----------------

title_label = tk.Label(
    root,
    text="LibBot - Library Management Chatbot",
    font=("Arial", 16, "bold")
)
title_label.pack()

# ----------------- CHAT AREA -----------------

chat_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    width=70,
    height=20
)

chat_area.pack(padx=10, pady=10)

# Welcome message
chat_area.insert(
    tk.END,
    "Bot: Welcome to LibBot!\n"
    "Bot: I can help you with:\n"
    "- Library Timings\n"
    "- Borrowing Limits\n"
    "- Book Renewal\n"
    "- Late Fees\n"
    "- Membership Information\n"
    "- Library Services\n\n"
)

# ----------------- INPUT AREA -----------------

entry = tk.Entry(
    root,
    width=50,
    font=("Arial", 12)
)
entry.pack(pady=5)

# Send message using Enter key
entry.bind("<Return>", lambda event: send_message())

# ----------------- SEND BUTTON -----------------

send_button = tk.Button(
    root,
    text="Send",
    font=("Arial", 12),
    command=send_message
)

send_button.pack(pady=5)

# ----------------- RUN APP -----------------

root.mainloop()