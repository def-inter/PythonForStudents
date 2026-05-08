"""
    source 11.10.py

    **11.10 (Tkinter: four cars) Write a program that simulates four cars racing, as shown in
    Figure 12.22.

    author Protasenya Yulian
    email nasamalashfreak@gmail.com
    version 2025.2.2(EAP) 18.09.2025
    group 10701325
"""

"""
    Car
    
    - canvas: Canvas
    - x: float
    - y: float
    - color_body: str
    - color_roof: str
    - id: str
    
    + __init__(canvas, x, y, color_body, color_roof)
    + create_car()
    + move(dx)
    
    
            ▲
            |
            |
    FourCarsRace (tk.Tk)
    
    - canvas_width: int
    - canvas_height: int
    - left_border: int
    - right_border: int
    - canvas: Canvas
    - cars: list
    - running: bool
    - after_id: int/None
    
    + __init__()
    + move_cars()
    + start_race()
    + pause_race()
"""

from math import *
from random import *
import tkinter as tk


class Car:
    def __init__(self, canvas, x, y, color_body="black", color_roof="gray"):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.color_body = color_body
        self.color_roof = color_roof
        self.id = None

        self.create_car()


    def create_car(self):
        if self.id:
            self.canvas.delete(self.id)


        tag = f"car_{id(self)}"

        self.canvas.create_rectangle(
            self.x, self.y - 10, self.x + 50, self.y - 20,
            fill=self.color_body, tags=tag
        )

        self.canvas.create_polygon(
            self.x + 10, self.y - 20,
            self.x + 20, self.y - 30,
            self.x + 30, self.y - 30,
            self.x + 40, self.y - 20,
            fill=self.color_roof, tags=tag
        )


        self.canvas.create_oval(
            self.x + 10, self.y, self.x + 20, self.y - 10,
            fill="gray", tags=tag
        )
        self.canvas.create_oval(
            self.x + 30, self.y, self.x + 40, self.y - 10,
            fill="gray", tags=tag
        )

        self.id = tag

    def move(self, dx):
        self.x += dx
        self.canvas.move(self.id, dx, 0)


class FourCarsRace(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Four Cars Racing")
        self.geometry("400x260")
        self.resizable(False, False)

        self.canvas_width = 400
        self.canvas_height = 400
        self.left_border = 20
        self.right_border = self.canvas_width - 70


        self.canvas = tk.Canvas(self, bg="#f0f0f0", width=self.canvas_width, height=self.canvas_height)
        self.canvas.pack(pady=10)


        self.cars = []


        colors = ["#e74c3c", "#3498db", "#2ecc71", "#f1c40f"]


        for i in range(4):
            y = 50 + i * 55
            car = Car(
                canvas=self.canvas,
                x=self.left_border,
                y=y,
                color_body=colors[i],
                color_roof="#2c3e50"
            )

            car.speed = uniform(0.8, 3.0)
            self.cars.append(car)


        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=5)

        tk.Button(btn_frame, text="Старт / Перезапустить", command=self.start_race).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Пауза", command=self.pause_race).pack(side="left", padx=5)

        self.running = False
        self.after_id = None

        self.start_race()
        self.mainloop()
    def move_cars(self):
        if not self.running:
            return

        for car in self.cars:
            car.move(car.speed)

            if car.x >= self.right_border:
                car.x = self.left_border
                car.speed = uniform(0.8, 3.0)
                car.create_car()

        self.after_id = self.after(16, self.move_cars)

    def start_race(self):
        self.running = True
        if self.after_id:
            self.after_cancel(self.after_id)
        self.move_cars()

    def pause_race(self):
        self.running = False
        if self.after_id:
            self.after_cancel(self.after_id)



if __name__ == "__main__":
    FourCarsRace()