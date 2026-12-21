import tkinter as tk
from tkinter import ttk, messagebox

from memory import RAM, Cache
from registers import Registers
from bus import SystemBus


# -------------------------------
# COMPUTER COMPONENTS
# -------------------------------

ram = RAM()
cache = Cache()
registers = Registers()
bus = SystemBus()

number1 = 0
number2 = 0
operation = "ADD"
result = 0
stage_index = 0
instruction_loaded = False

stages = [
    "FETCH",
    "DECODE",
    "EXECUTE",
    "STORE",
    "OUTPUT"
]


# -------------------------------
# MAIN WINDOW
# -------------------------------

window = tk.Tk()
window.title("Integrated Computer Architecture Explorer")
window.geometry("850x750")
window.configure(bg="#eaf2f8")

title = tk.Label(
    window,
    text="INTEGRATED COMPUTER ARCHITECTURE EXPLORER",
    font=("Arial", 17, "bold"),
    bg="#eaf2f8",
    fg="#17365d"
)
title.pack(pady=15)


# -------------------------------
# INPUT SECTION
# -------------------------------

input_frame = tk.Frame(window, bg="#eaf2f8")
input_frame.pack(pady=10)

tk.Label(
    input_frame,
    text="First Number:",
    font=("Arial", 11),
    bg="#eaf2f8"
).grid(row=0, column=0, padx=8, pady=8)

first_entry = tk.Entry(input_frame, font=("Arial", 12), width=12)
first_entry.grid(row=0, column=1, padx=8)

tk.Label(
    input_frame,
    text="Second Number:",
    font=("Arial", 11),
    bg="#eaf2f8"
).grid(row=1, column=0, padx=8, pady=8)

second_entry = tk.Entry(input_frame, font=("Arial", 12), width=12)
second_entry.grid(row=1, column=1, padx=8)

tk.Label(
    input_frame,
    text="Operation:",
    font=("Arial", 11),
    bg="#eaf2f8"
).grid(row=2, column=0, padx=8, pady=8)

operation_box = ttk.Combobox(
    input_frame,
    values=["ADD", "SUBTRACT", "MULTIPLY", "DIVIDE"],
    state="readonly",
    width=10,
    font=("Arial", 11)
)
operation_box.set("ADD")
operation_box.grid(row=2, column=1, padx=8)


# -------------------------------
# RESULT AND STATUS
# -------------------------------

result_label = tk.Label(
    window,
    text="Result: Waiting",
    font=("Arial", 14, "bold"),
    bg="#eaf2f8",
    fg="#17365d"
)
result_label.pack(pady=8)

status_label = tk.Label(
    window,
    text="CPU Status: Ready",
    font=("Arial", 11, "bold"),
    bg="#eaf2f8"
)
status_label.pack(pady=5)


# -------------------------------
# CPU STAGES
# -------------------------------

tk.Label(
    window,
    text="CPU INSTRUCTION CYCLE",
    font=("Arial", 13, "bold"),
    bg="#eaf2f8"
).pack(pady=8)

stages_display = tk.Text(
    window,
    height=7,
    width=75,
    font=("Consolas", 10)
)
stages_display.pack(pady=5)


# -------------------------------
# COMPONENT MONITOR
# -------------------------------

tk.Label(
    window,
    text="LIVE COMPUTER COMPONENT MONITOR",
    font=("Arial", 13, "bold"),
    bg="#eaf2f8",
    fg="#17365d"
).pack(pady=10)

monitor_frame = tk.Frame(window, bg="white", bd=2, relief="groove")
monitor_frame.pack(pady=5, padx=20, fill="x")

memory_label = tk.Label(
    monitor_frame,
    text="RAM: Empty",
    font=("Arial", 10),
    bg="white",
    wraplength=750
)
memory_label.pack(pady=5)

cache_label = tk.Label(
    monitor_frame,
    text="Cache: Empty",
    font=("Arial", 10),
    bg="white",
    wraplength=750
)
cache_label.pack(pady=5)

register_label = tk.Label(
    monitor_frame,
    text="Registers: Empty",
    font=("Arial", 10),
    bg="white",
    wraplength=750
)
register_label.pack(pady=5)

bus_label = tk.Label(
    monitor_frame,
    text="System Bus: Empty",
    font=("Arial", 10),
    bg="white",
    wraplength=750
)
bus_label.pack(pady=5)


# -------------------------------
# LOAD INSTRUCTION
# -------------------------------

def load_instruction():
    global number1, number2, operation
    global stage_index, instruction_loaded, result

    try:
        number1 = float(first_entry.get())
        number2 = float(second_entry.get())
    except ValueError:
        messagebox.showerror(
            "Input Error",
            "Please enter valid numbers."
        )
        return

    operation = operation_box.get()

    if operation == "DIVIDE" and number2 == 0:
        messagebox.showerror(
            "Math Error",
            "Cannot divide by zero."
        )
        return

    stage_index = 0
    instruction_loaded = True
    result = 0

    stages_display.delete("1.0", tk.END)
    stages_display.insert(
        tk.END,
        "Instruction loaded successfully.\n"
    )

    result_label.config(text="Result: Processing")
    status_label.config(text="CPU Status: Instruction Loaded")

    update_monitor()


# -------------------------------
# UPDATE COMPONENT MONITOR
# -------------------------------

def update_monitor():
    memory_label.config(text=f"RAM: {ram.data}")
    cache_label.config(text=f"Cache: {cache.data}")
    register_label.config(text=f"Registers: {registers.registers}")
    bus_label.config(text=f"System Bus: {bus.data}")


# -------------------------------
# RESET COMPUTER
# -------------------------------

def reset():
    global stage_index, instruction_loaded
    global number1, number2, result

    ram.data.clear()
    cache.data.clear()
    registers.registers.clear()
    bus.clear()

    stage_index = 0
    instruction_loaded = False
    number1 = 0
    number2 = 0
    result = 0

    first_entry.delete(0, tk.END)
    second_entry.delete(0, tk.END)
    operation_box.set("ADD")

    stages_display.delete("1.0", tk.END)

    result_label.config(text="Result: Waiting")
    status_label.config(text="CPU Status: Ready")

    update_monitor()


# -------------------------------
# STEP-BY-STEP SIMULATION
# -------------------------------

def step_simulation():
    global stage_index, result

    if not instruction_loaded:
        messagebox.showwarning(
            "Warning",
            "Please load an instruction first."
        )
        return

    if stage_index >= 5:
        messagebox.showinfo(
            "Completed",
            "Instruction execution is complete."
        )
        return

    if stage_index == 0:
        message = "FETCH: Instruction fetched."

    elif stage_index == 1:
        message = (
            f"DECODE: Operation {operation}, "
            f"Numbers {number1} and {number2}."
        )

    elif stage_index == 2:
        if operation == "ADD":
            result = number1 + number2
        elif operation == "SUBTRACT":
            result = number1 - number2
        elif operation == "MULTIPLY":
            result = number1 * number2
        elif operation == "DIVIDE":
            result = number1 / number2

        message = f"EXECUTE: ALU calculated {result}."

    elif stage_index == 3:
        ram.store(101, number2)
        ram.store(102, result)
        cache.store(102, result)
        registers.write("ACC", result)
        bus.send(result)

        message = "STORE: Result saved in RAM, Cache, Register and Bus."

    elif stage_index == 4:
        result_label.config(text=f"Result: {result}")
        status_label.config(text="CPU Status: Completed")
        message = "OUTPUT: Final result displayed."

    stages_display.insert(tk.END, message + "\n")
    stages_display.see(tk.END)

    update_monitor()

    stage_index += 1


# -------------------------------
# RUN ALL REMAINING STAGES
# -------------------------------

def run_simulation():
    if not instruction_loaded:
        messagebox.showwarning(
            "Warning",
            "Please load an instruction first."
        )
        return

    while stage_index < 5:
        step_simulation()


# -------------------------------
# CONTROL BUTTONS
# -------------------------------

button_frame = tk.Frame(window, bg="#eaf2f8")
button_frame.pack(pady=15)

tk.Button(
    button_frame,
    text="LOAD INSTRUCTION",
    command=load_instruction,
    width=18,
    bg="#2874a6",
    fg="white"
).grid(row=0, column=0, padx=5)

tk.Button(
    button_frame,
    text="STEP",
    command=step_simulation,
    width=12,
    bg="#239b56",
    fg="white"
).grid(row=0, column=1, padx=5)

tk.Button(
    button_frame,
    text="RUN",
    command=run_simulation,
    width=12,
    bg="#7d3c98",
    fg="white"
).grid(row=0, column=2, padx=5)

tk.Button(
    button_frame,
    text="RESET",
    command=reset,
    width=12,
    bg="#c0392b",
    fg="white"
).grid(row=0, column=3, padx=5)


# -------------------------------
# START APPLICATION
# -------------------------------

update_monitor()
window.mainloop()