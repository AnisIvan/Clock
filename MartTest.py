import tkinter as tk
import time


def update_time():
    current_time = time.strftime("%H:%M:%S")
    label.config(text=current_time)
    root.after(1000, update_time)  # Обновляем каждую секунду


# Создаём окно
root = tk.Tk()
root.title("Цифровые часы")
root.geometry("200x100")

# Создаём метку для отображения времени
label = tk.Label(
    root,
    font=("Arial", 24),
    bg="black",
    fg="green"
)
label.pack(expand=True)

# Запускаем обновление времени
update_time()

# Запускаем главный цикл окна
root.mainloop()
