import tkinter as tk

def calculate(operation):
    try:
        a = float(entry1.get())
        b = float(entry2.get())

        if operation == "ADD":
            result = a + b
        elif operation == "SUBTRACT":
            result = a - b
        elif operation == "MULTIPLY":
            result = a * b
        elif operation == "DIVIDE":
            if b == 0:
                result_label.config(text="Cannot divide by zero!")
                return
            result = a / b

        result_label.config(text="Result: " + str(result))

    except ValueError:
        result_label.config(text="Enter valid numbers")

def reset():
    entry1.delete(0, tk.END)
    entry2.delete(0, tk.END)
    result_label.config(text="Result: ")

window = tk.Tk()
window.title("Computer Architecture Explorer")
window.geometry("420x430")

tk.Label(window, text="Computer Architecture Explorer",
         font=("Arial", 16, "bold")).pack(pady=15)

tk.Label(window, text="First Number").pack()
entry1 = tk.Entry(window)
entry1.pack(pady=5)

tk.Label(window, text="Second Number").pack()
entry2 = tk.Entry(window)
entry2.pack(pady=5)

for operation in ["ADD", "SUBTRACT", "MULTIPLY", "DIVIDE"]:
    tk.Button(
        window,
        text=operation,
        command=lambda op=operation: calculate(op)
    ).pack(pady=5)

result_label = tk.Label(window, text="Result: ",
                        font=("Arial", 14, "bold"))
result_label.pack(pady=10)

tk.Button(window, text="RESET", command=reset).pack(pady=5)

window.mainloop()