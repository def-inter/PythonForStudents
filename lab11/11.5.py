"""
    source 11.5.py

    **11.5 (Game: Tic-tac-toe) Write a program that plays the tic-tac-toe game. Two players
take turns clicking an available cell in a grid with their respective tokens (either X or O).
When one player has placed three tokens in a horizontal, vertical, or diagonal row on the
grid, the game is over and that player has won. A draw (no winner) occurs when all the
cells in the grid have been filled with tokens and neither player has achieved a win. Figure
12.17 shows the representative sample runs of the example.

    author Protasenya Yulian
    email nasamalashfreak@gmail.com
    version 2025.2.2(EAP) 18.09.2025
    group 10701325
"""
"""
    Label
            ▲
            |
            |
    Cells
    
    - oImage: PhotoImage
    - xImage: PhotoImage
    - emptyImage: PhotoImage
    - frame: Frame
    - canvases: list
    - current_player: str
    - list: list
    - count: int
    - status_label: Label
    
    + __init__()
    + on_click(row, col)
"""

import math
from tkinter import *

class Cells(Label):
    def __init__(self):
        window = Tk()
        window.title("Tic-Tac-Toe")
        window.geometry("400x400+550+280")

        self.oImage = PhotoImage(file='o.gif')
        self.xImage = PhotoImage(file='x.gif')
        self.emptyImage = PhotoImage(file='empty.gif')

        self.frame = Frame(window, height=400, width=400)
        self.frame.pack()

        self.canvases = []
        self.current_player = "X"
        self.list = [[0,0,0],[0,0,0],[0,0,0]]
        self.count = 0
        for i in range(3):
            for j in range(3):
                cell = Frame(self.frame)
                cell.grid(row=i, column=j, padx=4, pady=4)

                canvas = Canvas(cell, width=104, height=104, bg='white')
                canvas.pack()

                canvas.create_image(52, 52, image=self.emptyImage, tags=f"img_{i}_{j}")
                canvas.image = self.emptyImage

                # Привязываем клик
                canvas.bind("<Button-1>", lambda e, r=i, c=j: self.on_click(r, c))

                self.canvases.append((canvas, i, j))

        self.status_label = Label(window, text='Ход X', font=('Arial', 14))
        self.status_label.pack()

        window.mainloop()

    def on_click(self, row, col):
        for canvas, i, j in self.canvases:
            if i == row and j == col:
                current_image = canvas.image


                if current_image == self.emptyImage:
                    if self.current_player == "X":
                        canvas.itemconfig(f"img_{i}_{j}", image=self.xImage)
                        canvas.image = self.xImage
                        self.current_player = "O"
                        self.status_label.config(text='Ход O')
                        self.list[i][j] = 10
                    else:
                        canvas.itemconfig(f"img_{i}_{j}", image=self.oImage)
                        canvas.image = self.oImage
                        self.current_player = "X"
                        self.status_label.config(text='Ход X')
                        self.list[i][j] = 1
        self.count += 1
        for i in range(3):
            if self.list[i][0] + self.list[i][1] +self.list[i][2] == 3 :
                self.status_label.config(text='Выйграли O')
            if self.list[i][0] + self.list[i][1] +self.list[i][2]== 30 :
                self.status_label.config(text='Выйграли X')
        for i in range(3):
            if self.list[0][i] + self.list[1][i] +self.list[2][i] == 3 :
                self.status_label.config(text='Выйграли O')
            if self.list[0][i] + self.list[1][i] +self.list[2][i] == 30 :
                self.status_label.config(text='Выйграли X')
        if self.list[0][0] + self.list[1][1] + self.list[2][2] == 3 :
            self.status_label.config(text='Выйграли O')
        elif self.list[0][0] + self.list[1][1] + self.list[2][2] == 30 :
            self.status_label.config(text='Выйграли X')
        if self.list[2][0] + self.list[1][1] + self.list[0][2] == 3 :
            self.status_label.config(text='Выйграли O')
        elif self.list[2][0] + self.list[1][1] + self.list[0][2] == 30 :
            self.status_label.config(text='Выйграли X')

Cells()