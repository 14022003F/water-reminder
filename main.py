import tkinter as tk
from tkinter import messagebox
import time
import threading
import random
from datetime import datetime
from tkinter import ttk


# ---------- THEME COLORS ----------
BG = "#ffeef5"
CARD = "#ffffff"
BTN = "#ffb6c1"
BTN_TEXT = "#ffffff"
TEXT = "#5a4a4a"
ACCENT = "#ff69b4"


# ---------- APP STATE ----------
count = 0
goal = 8
running = False

messages = [
    "Drink water cutie 💕",
    "Hydration time 🧃",
    "Sip sip princess 💧",
    "Water = glow up ✨",
    "Go drink now 😤"
]

# ---------- FUNCTIONS ----------
def start_reminder():
    global running
    if running:
        return
    
    try:
        interval = int(entry.get()) * 60
    except:
        messagebox.showerror("Error", "Enter a number 😤")
        return
    
    running = True
    threading.Thread(target=reminder_loop, args=(interval,), daemon=True).start()
    threading.Thread(target=midnight_reset_loop, daemon=True).start()
    status_label.config(text="Running 💚")

def reminder_loop(interval):
    global running
    while running:
        time.sleep(interval)
        msg = random.choice(messages)
        messagebox.showinfo("Hydration Reminder 💧", msg)

def midnight_reset_loop():
    global count, running
    last_day = datetime.now().day

    while running:
        time.sleep(30)
        current_day = datetime.now().day

        if current_day != last_day:
            count = 0
            counter_label.config(text="0 glasses 💧")
            progress["value"] = 0
            update_mascot()


def update_mascot():
    if count == 0:
        mascot.config(text="😴", fg="#999")
    elif count < goal:
        mascot.config(text="🙂", fg="#ff69b4")
    elif count >= goal:
        mascot.config(text="🥳", fg="#52b788")

def drink_water():
    global count
    count += 1
    counter_label.config(text=f"{count} glasses 💧")

    percent = (count / goal) * 100
    progress["value"] = percent

    update_mascot()

    if count == goal:
        messagebox.showinfo("Goal reached 🎉", "You hit your hydration goal!")



def stop_reminder():
    global running
    running = False
    status_label.config(text="Stopped 💤")

# ---------- WINDOW ----------
root = tk.Tk()
root.title("Cute Hydration App 💧")
root.geometry("320x330")
root.configure(bg=BG)

style = ttk.Style()
style.theme_use("default")

style.configure(
    "Cute.Horizontal.TProgressbar",
    troughcolor="#ffd6e7",
    background="#ff69b4",
    thickness=20,
    bordercolor="#ffd6e7",
    lightcolor="#ff69b4",
    darkcolor="#ff69b4"
)

card = tk.Frame(root, bg=CARD, padx=20, pady=20)
card.pack(padx=15, pady=15, fill="both", expand=True)

title = tk.Label(card, text="Hydration Buddy 🎀", font=("Comic Sans MS", 16, "bold"), bg=CARD, fg=ACCENT)
title.pack(pady=10)
mascot = tk.Label(card, text="😴", font=("Arial", 40), bg=CARD)
mascot.pack()


tk.Label(card, text="Reminder interval (min)", bg=CARD, fg=TEXT).pack()

entry = tk.Entry(card, justify="center", font=("Arial", 11))
entry.pack(pady=5)

def cute_btn(text, cmd):
    return tk.Button(
        card,
        text=text,
        command=cmd,
        bg=BTN,
        fg=BTN_TEXT,
        activebackground=ACCENT,
        activeforeground="white",
        relief="flat",
        padx=10,
        pady=5,
        font=("Arial", 10, "bold")
    )

cute_btn("Start 🌸", start_reminder).pack(pady=5)
cute_btn("Stop 💤", stop_reminder).pack(pady=5)
cute_btn("I drank water 💧", drink_water).pack(pady=10)

counter_label = tk.Label(card, text="0 glasses 💧", font=("Arial", 13, "bold"), bg=CARD, fg=TEXT)
counter_label.pack()
progress = ttk.Progressbar(
    card,
    style="Cute.Horizontal.TProgressbar",
    length=200,
    mode="determinate"
)
progress.pack(pady=10)


status_label = tk.Label(card, text="Not running", bg=CARD, fg="gray")
status_label.pack(pady=10)

root.mainloop()

