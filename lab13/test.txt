"""
    source 13.5.py

    *13.5 ( Tkinter : подсчитайте количество вхождений каждой буквы ) Повторите
предыдущее упражнение, чтобы отобразить гистограмму результата, как показано
на рисунке 14.4. Вам необходимо отобразить сообщение в окне сообщений, если
файл не существует.

    author Protasenya Yulian
    email nasamalashfreak@gmail.com
    version 2025.2.2(EAP) 18.09.2025
    group 10701325
"""

import tkinter as tk
import tkinter.filedialog
from tkinter import *

class OccurenceOfLettersHistograms:
    def __init__(self):
        self.txt = ''
        self.dictionary = {}
        self.max_count = 0
        self.behavior = False

        self.window = tk.Tk()
        self.window.title("Occurence Of Letters Histograms")


        self.center_window(750, 520)

        self.create_widgets()
        self.window.mainloop()

    def center_window(self, width, height):
        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.window.geometry(f"{width}x{height}+{x}+{y}")

    def create_widgets(self):

        self.top_frame = Frame(self.window)
        self.top_frame.pack(padx=15, pady=(15, 8), fill=tk.BOTH, expand=True)


        self.canvas = Canvas(self.top_frame, bg="#f0f0f0", highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)


        self.bottom_frame = Frame(self.window)
        self.bottom_frame.pack(padx=15, pady=(5, 15), fill=tk.X)


        self.label = Label(self.bottom_frame, text="Enter a file name:")
        self.label.grid(row=0, column=0, padx=(0, 5), sticky="e")


        self.entry = Entry(self.bottom_frame, width=25)
        self.entry.grid(row=0, column=1, padx=5)


        self.btn1 = Button(self.bottom_frame,
                           text="Выбрать файл",
                           width=15,
                           command=self.open_file)
        self.btn1.grid(row=0, column=2, padx=8)


        self.btn2 = Button(self.bottom_frame,
                           text="Результат",
                           width=12,
                           command=self.show_result)
        self.btn2.grid(row=0, column=3, padx=8)

    def open_file(self):
        if not self.behavior:
            path = tk.filedialog.askopenfilename(
                title="Выберите файл"

            )

            if path:
                try:
                    with open(path, 'r', encoding='utf-8') as f:
                        self.txt = f.read()

                    self.behavior = True
                    filename = path.split("/")[-1]
                    self.window.title(f"Occurence Of Letters Histograms — {filename}")




                except Exception as e:
                    print(f"Ошибка открытия файла: {e}")

    def show_result(self):

        if not self.txt:
            return

        self.dictionary = {}
        ABC = 'abcdefghijklmnopqrstuvwxyz'
        self.max_count = 0

        for c in ABC:
            count = self.txt.lower().count(c)
            self.dictionary[c] = count
            if count > self.max_count:
                self.max_count = count

        self.draw_histogram()

    def draw_histogram(self):

        self.canvas.delete("all")

        if self.max_count == 0:
            return


        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()

        if canvas_width < 100:
            canvas_width = 700
            canvas_height = 380

        bar_width = 20
        spacing = 8
        total_width = 26 * (bar_width + spacing)
        start_x = (canvas_width - total_width) // 2

        max_height = canvas_height - 80

        for i, c in enumerate('abcdefghijklmnopqrstuvwxyz'):
            count = self.dictionary.get(c, 0)
            if self.max_count > 0:
                bar_height = int((count / self.max_count) * max_height)
            else:
                bar_height = 0

            x1 = start_x + i * (bar_width + spacing)
            y1 = canvas_height - 50 - bar_height
            x2 = x1 + bar_width
            y2 = canvas_height - 50

            self.canvas.create_rectangle(x1, y1, x2, y2, fill="blue", outline="darkblue")

            self.canvas.create_text(x1 + bar_width//2, canvas_height - 30,
                                    text=c, font=("Cambria", 10, "bold"))


            self.canvas.create_text(x1 + bar_width//2, y1 - 10,
                                        text=str(count), font=("Cambria", 9))

        self.canvas.create_text(canvas_width//2, 20,
                                text="Occurence Of Letters Histograms",
                                font=("Cambria", 14, "bold"))


OccurenceOfLettersHistograms()