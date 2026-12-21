import tkinter as tk
import subprocess
import sys
import os

window = tk.Tk()
window.title("Integrated Computer Architecture Explorer")
window.geometry("600x450")
window.configure(bg="#eaf2f8")

title = tk.Label(
    window,
    text="INTEGRATED COMPUTER\nARCHITECTURE EXPLORER",
    font=("Arial", 20, "bold"),
    bg="#eaf2f8",
    fg="#17365d"
)
title.pack(pady=35)

description = tk.Label(
    window,
    text="Explore CPU, ALU, RAM, Cache, Registers and System Bus",
    font=("Arial", 11),
    bg="#eaf2f8"
)
description.pack(pady=10)

def open_gui():
    subprocess.Popen([sys.executable, "gui.py"])

def open_architecture():
    subprocess.Popen([sys.executable, "architecture.py"])

tk.Button(
    window,
    text="OPEN COMPUTER SIMULATOR",
    command=open_gui,
    font=("Arial", 12, "bold"),
    bg="#2874a6",
    fg="white",
    width=28,
    height=2
).pack(pady=20)

tk.Button(
    window,
    text="OPEN ARCHITECTURE DIAGRAM",
    command=open_architecture,
    font=("Arial", 12, "bold"),
    bg="#239b56",
    fg="white",
    width=28,
    height=2
).pack(pady=10)

tk.Label(
    window,
    text="Educational Computer Architecture Project",
    font=("Arial", 9),
    bg="#eaf2f8"
).pack(side="bottom", pady=15)

window.mainloop()