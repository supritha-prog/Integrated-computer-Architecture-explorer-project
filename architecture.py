import tkinter as tk

window = tk.Tk()
window.title("Computer Architecture Diagram")
window.geometry("850x600")
window.configure(bg="white")

canvas = tk.Canvas(
    window, width=820, height=530, bg="white"
)
canvas.pack(pady=20)

def draw_box(x1, y1, x2, y2, title):
    canvas.create_rectangle(
        x1, y1, x2, y2,
        fill="lightblue", outline="black", width=2
    )
    canvas.create_text(
        (x1+x2)/2, (y1+y2)/2,
        text=title, font=("Arial", 13, "bold")
    )

def draw_arrow(x1, y1, x2, y2):
    canvas.create_line(
        x1, y1, x2, y2,
        arrow=tk.LAST, width=2
    )

# Input and output
draw_box(30, 200, 160, 270, "INPUT")
draw_box(660, 200, 790, 270, "OUTPUT")

# CPU components
draw_box(260, 50, 560, 150, "CPU")
draw_box(280, 75, 410, 125, "ALU")
draw_box(430, 75, 540, 125, "REGISTERS")

# Memory
draw_box(280, 350, 410, 420, "CACHE")
draw_box(430, 350, 560, 420, "RAM")

# Connections
draw_arrow(160, 235, 260, 100)
draw_arrow(560, 100, 660, 235)
draw_arrow(410, 125, 430, 125)
draw_arrow(410, 385, 430, 385)
draw_arrow(410, 150, 345, 350)
draw_arrow(495, 150, 495, 350)

canvas.create_text(
    410, 475,
    text="SYSTEM BUS",
    font=("Arial", 16, "bold")
)

canvas.create_line(
    160, 450, 660, 450,
    width=3, fill="blue"
)

window.mainloop()