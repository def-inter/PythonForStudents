"""
    source 13.4.py

    *13.4 ( Tkinter : подсчитайте количество вхождений каждой буквы ) Перепишите
листинг 14.5, используя программу с графическим интерфейсом, чтобы позволить
пользователю вводить файл из поля ввода, как показано на рисунке 14.3a. Вы также
можете выбрать файл, нажав кнопку «Обзор» , чтобы отобразить диалоговое окно
«Открыть файл», как показано на рисунке 14.3b. Выбранный файл отображается в
поле ввода. Нажатие кнопки «Показать результат» отображает результат в
текстовом виджете. Вам необходимо отобразить сообщение в окне сообщений, если
файл не существует.

    author Protasenya Yulian
    email nasamalashfreak@gmail.com
    version 2025.2.2(EAP) 18.09.2025
    group 10701325
"""

import tkinter as tk
import tkinter.filedialog
from tkinter import *



class OccurenceOfLetters:
    def __init__(self):
        self.txt = ''
        self.output = ''
        self.behavior = False
        self.window = tk.Tk()
        self.window.title("Occurence Of Letters")

        # Маленькое окно
        self.center_window(600, 450)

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
        self.top_frame.pack(padx=10, pady=(10, 5), fill=tk.BOTH, expand=True)

        self.scrollbar = Scrollbar(self.top_frame)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.text_widget = Text(self.top_frame,
                                wrap=tk.WORD,
                                font=("Consolas", 10),
                                yscrollcommand=self.scrollbar.set,
                                bg="#f8f8f8")
        self.text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.scrollbar.config(command=self.text_widget.yview)


        self.bottom_frame = Frame(self.window)
        self.bottom_frame.pack(padx=10, pady=(5, 15), fill=tk.X)

        self.label = Label(self.bottom_frame,text='Enter a file name').grid(column=1,row=0)
        self.entry = Entry(self.bottom_frame)
        self.content = self.entry.get()
        self.entry.grid(column=2, row=0)

        self.btn1 = Button(self.bottom_frame,
                          text="Выбрать файл",


                          command=self.open_file)
        self.btn1.grid(padx=10,column=3,row = 0)
        self.btn2 = Button(self.bottom_frame,
                          text="Результат",
                           command=self.open_file
                          )
        self.btn2.grid(padx=10, column=4, row=0)
    def open_file(self):
        if self.behavior == False:
            path = tkinter.filedialog.askopenfilename(
                title="Выберите файл"
            )

            if path:
                try:
                    with open(path, 'r', encoding='utf-8') as f:
                        self.txt = f.read()
                        self.behavior = True


                    filename = path.split("/")[-1]
                    self.window.title(f"Occurence Of Letters — {filename}")

                except Exception as e:
                    print(f"Ошибка открытия файла: {e}")
        else:
            self.to_count_occurences()
    def to_count_occurences(self):
        self.output = ''
        ABC = 'abcdefghijklmnopqrstuvwxyz'

        for c in ABC:
            count = self.txt.lower().count(c)
            if count > 0:
                self.output += f"{c} appears {count} times\n"

        self.text_widget.delete(1.0, tk.END)
        self.text_widget.insert('1.0', self.output)




OccurenceOfLetters()