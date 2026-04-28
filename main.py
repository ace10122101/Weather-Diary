import tkinter as tk
from tkinter import ttk, messagebox
import json
from datetime import datetime

class WeatherDiaryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Weather Diary — Дневник погоды")
        self.data_file = "weather_data.json"
        self.entries = self.load_data()

        # --- Форма ввода ---
        frame_input = tk.LabelFrame(root, text="Новая запись", padx=10, pady=10)
        frame_input.pack(padx=10, pady=5, fill="x")

        tk.Label(frame_input, text="Дата (ГГГГ-ММ-ДД):").grid(row=0, column=0)
        self.ent_date = tk.Entry(frame_input)
        self.ent_date.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.ent_date.grid(row=0, column=1, padx=5)

        tk.Label(frame_input, text="Температура (°C):").grid(row=0, column=2)
        self.ent_temp = tk.Entry(frame_input)
        self.ent_temp.grid(row=0, column=3, padx=5)

        tk.Label(frame_input, text="Описание:").grid(row=1, column=0, pady=5)
        self.ent_desc = tk.Entry(frame_input)
        self.ent_desc.grid(row=1, column=1, padx=5)

        self.var_precip = tk.StringVar(value="Нет")
        tk.Label(frame_input, text="Осадки:").grid(row=1, column=2)
        tk.OptionMenu(frame_input, self.var_precip, "Да", "Нет").grid(row=1, column=3)

        btn_add = tk.Button(frame_input, text="Добавить запись", command=self.add_entry, bg="#e3f2fd")
        btn_add.grid(row=1, column=4, padx=10)

        # --- Фильтры ---
        frame_filter = tk.LabelFrame(root, text="Фильтрация", padx=10, pady=5)
        frame_filter.pack(fill="x", padx=10)

        tk.Label(frame_filter, text="Мин. темп-ра:").pack(side="left")
        self.ent_filter_temp = tk.Entry(frame_filter, width=5)
        self.ent_filter_temp.pack(side="left", padx=5)
        
        btn_filter = tk.Button(frame_filter, text="Применить", command=self.update_table)
        btn_filter.pack(side="left", padx=5)
        
        btn_reset = tk.Button(frame_filter, text="Сброс", command=self.reset_filter)
        btn_reset.pack(side="left")

        # --- Таблица ---
        self.tree = ttk.Treeview(root, columns=("Дата", "Темп", "Описание", "Осадки"), show='headings')
        self.tree.heading("Дата", text="Дата")
        self.tree.heading("Темп", text="Темп. (°C)")
        self.tree.heading("Описание", text="Описание")
        self.tree.heading("Осадки", text="Осадки")
        self.tree.pack(padx=10, pady=5, fill="both", expand=True)

        self.update_table()

    def add_entry(self):
        date_str = self.ent_date.get().strip()
        temp_str = self.ent_temp.get().strip()
        desc = self.ent_desc.get().strip()
        precip = self.var_precip.get()

        if not desc:
            messagebox.showerror("Ошибка", "Описание не может быть пустым!")
            return

        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            temp = float(temp_str)
        except ValueError:
            messagebox.showerror("Ошибка", "Проверьте формат даты (ГГГГ-ММ-ДД) и температуры (число)!")
            return

        self.entries.append({"date": date_str, "temp": temp, "desc": desc, "precip": precip})
        self.save_data()
        self.update_table()
        self.ent_temp.delete(0, tk.END)
        self.ent_desc.delete(0, tk.END)

    def reset_filter(self):
        self.ent_filter_temp.delete(0, tk.END)
        self.update_table()

    def update_table(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        
        min_temp_str = self.ent_filter_temp.get().strip()
        
        for e in self.entries:
            try:
                if min_temp_str and e['temp'] < float(min_temp_str):
                    continue
            except ValueError: pass

            self.tree.insert("", "end", values=(e['date'], e['temp'], e['desc'], e['precip']))

    def save_data(self):
        with open(self.data_file, "w", encoding="utf-8") as f:
            json.dump(self.entries, f, ensure_ascii=False)

    def load_data(self):
        try:
            with open(self.data_file, "r", encoding="utf-8") as f:
                return json.load(f)
        except: return []

if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherDiaryApp(root)
    root.mainloop()
