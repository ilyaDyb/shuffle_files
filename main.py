import os
import random
import re
import tkinter as tk
from tkinter import filedialog, messagebox

def shuffle_songs():
    folder = filedialog.askdirectory(title="Выбери папку с песнями")
    if not folder:
        return

    files = [f for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f))]
    if not files:
        messagebox.showerror("Ошибка", "В папке нет файлов")
        return

    # Убираем старую нумерацию, если она есть
    cleaned_files = []
    pattern = re.compile(r"^\d+_")  # начало имени: цифры + _
    for filename in files:
        name, ext = os.path.splitext(filename)
        new_name = pattern.sub("", name) + ext
        if new_name != filename:
            os.rename(os.path.join(folder, filename), os.path.join(folder, new_name))
        cleaned_files.append(new_name)

    # Перемешиваем
    random.shuffle(cleaned_files)

    digits = len(str(len(cleaned_files)))
    for i, filename in enumerate(cleaned_files, start=1):
        old_path = os.path.join(folder, filename)
        name, ext = os.path.splitext(filename)
        new_name = f"{i:0{digits}d}_{name}{ext}"
        new_path = os.path.join(folder, new_name)
        os.rename(old_path, new_path)

    messagebox.showinfo("Готово", "Песни перемешаны!")

# UI
root = tk.Tk()
root.title("Перемешиватель песен")
root.geometry("300x150")

label = tk.Label(root, text="Выбери папку с песнями и перемешай", wraplength=280)
label.pack(pady=10)

btn = tk.Button(root, text="Выбрать и перемешать", command=shuffle_songs)
btn.pack(pady=20)

root.mainloop()

