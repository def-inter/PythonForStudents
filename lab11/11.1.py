"""
    source 11.1.py

    **11.1 (The Triangle class) Design a class named Triangle that extends the GeometricObject
    class. The Triangle class contains:
         Three float data fields named side1, side2, and side3 to denote the three sides of
        the triangle.
         A constructor that creates a triangle with the specified side1, side2, and side3
        with default values 1.0.
         The accessor methods for all three data fields.
         A method named getArea() that returns the area of this triangle.
         A method named getPerimeter() that returns the perimeter of this triangle.
         A method named __str__() that returns a string description for the triangle.

    author Protasenya Yulian
    email nasamalashfreak@gmail.com
    version 2025.2.2(EAP) 18.09.2025
    group 10701325
"""


"""
    - _filled: bool
    - _color: str
    
    + __init__()
    
    
            ▲
            |
            |
    Triangle
    
    - __side1: float
    - __side2: float
    - __side3: float
    
    + __init__()
    + get_side1()
    + get_side2()
    + get_side3()
    + getArea()
    + getPerimeter()
    + __str__()
"""


import math
from tkinter import *
class GeometricObject:
    def __init__(self,filled = False,color = "white"):
        self._filled = filled
        self._color = color

class Triangle(GeometricObject):
    def __init__(self,side1 = 1.0, side2 = 1.0, side3 = 1.0,filled = False,color = "white"):
        super().__init__(color,filled)
        self.__side1 = side1
        self.__side2 = side2
        self.__side3 = side3
    def get_side1(self):
        return self.__side1
    def get_side2(self):
        return self.__side3
    def get_side3(self):
        return self.__side3
    def getArea(self):
        p = (self.__side1 + self.__side2 + self.__side3) / 2
        S = math.sqrt(p * (p - self.__side1) * (p - self.__side2) * (p - self.__side3))
        return f"Area of triangle: {S}"
    def getPerimeter(self):
        return f"Perimeter of triangle: {self.__side1 + self.__side2 + self.__side3}"
    def __str__(self):
        return "Triangle: side1 = " + str(self.__side1) + ", side2 = " + str(self.__side2) + ", side3 = " + str(self.__side3)

sides = [int(i) for i in input("Enter sides of tringle:").split(' ')]
color = input("Enter the color of triangle:")
indicated = input("Tringle filled or not(1 of 0):")

triangle1 = Triangle(sides[0],sides[1],sides[2])
print(triangle1.getPerimeter())
print(triangle1.getArea())
print("The color of tringle:",color)
print("Tringle filled or no(1 of 0):",indicated)
print()
print()
