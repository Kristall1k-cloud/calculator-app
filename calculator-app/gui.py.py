import tkinter as tk
from calculator_codes import calculate


def run_gui():
    root = tk.Tk()
    root.title("Калькулятор")
    root.resizable(False, False)

    # Поле ввода
    entry = tk.Entry(root, width=30, font=("Consolas", 14),
                     justify="right", relief="sunken", bd=2)
    entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="ew")
    entry.focus_set()

    # Строка результата
    result_label = tk.Label(root, text="", font=("Arial", 14), anchor="e")
    result_label.grid(row=1, column=0, columnspan=4, sticky="ew", padx=10)

    def calculate_btn(event=None):
        expr = entry.get().strip()
        if not expr:
            return
        try:
            result = calculate(expr)
            result_label.config(text=f"= {result}", fg="green")
            entry.delete(0, tk.END)
            entry.insert(0, str(result))   # результат можно продолжать считать
            entry.icursor(tk.END)
        except Exception as e:
            result_label.config(text=f"Ошибка: {e}", fg="red")

    def add_text(text):
        entry.insert(tk.END, text)
        entry.focus_set()

    def clear_all():
        entry.delete(0, tk.END)
        result_label.config(text="", fg="black")

    def backspace():
        current = entry.get()
        entry.delete(len(current) - 1, tk.END)
        entry.focus_set()

    # Кнопки
    buttons = [
        ["C", "(", ")", "⌫"],
        ["7", "8", "9", "/"],
        ["4", "5", "6", "*"],
        ["1", "2", "3", "-"],
        ["0", ".", "=", "+"],
    ]

    actions = {
        "=": calculate_btn,
        "C": clear_all,
        "⌫": backspace,
    }

    for r, row in enumerate(buttons):
        for c, text in enumerate(row):
            command = actions.get(text, lambda t=text: add_text(t))
            bg = "lightblue" if text == "=" else ("lightgray" if text in actions else "white")
            tk.Button(root, text=text, width=6, height=2,
                      font=("Consolas", 12), bg=bg,
                      command=command
                      ).grid(row=r + 2, column=c, padx=3, pady=3, sticky="nsew")

    # Растягивание ячеек
    for i in range(4):
        root.columnconfigure(i, weight=1)

    # Работа с клавиатуры
    root.bind("<Return>", calculate_btn)
    root.bind("<KP_Enter>", calculate_btn)
    root.bind("<Escape>", lambda event: clear_all())
    root.bind("<BackSpace>", lambda event: backspace())

    # Разрешённые клавиши печатаются в поле как обычно,
    # остальное перехватываем, чтобы не ломать выражение
    allowed = "0123456789.+-*/()"
    root.bind("<Key>", lambda event: "break" if event.char not in allowed else None)

    root.mainloop()


if __name__ == "__main__":
    run_gui()
