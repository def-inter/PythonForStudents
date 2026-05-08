"""
    source 12.12.py

    12.12 ( Ошибка треугольника class) Определите класс исключений с именем
TriangleError. который расширяет RuntimeError. Класс TriangleError содержит поля
private date side1, side2 и side3 с методами доступа для трех стороны треугольника.
Измените класс Triangle в упражнении 12.1, чтобы он выбрасывал TriangleError
исключение, если три данные стороны не могут образовать треугольник.

    author Protasenya Yulian
    email nasamalashfreak@gmail.com
    version 2025.2.2(EAP) 18.09.2025
    group 10701325
"""

import math


class TriangleError(RuntimeError):
  def __init__(self, message, side1, side2, side3):
    super().__init__(message)
    self.__sides = [side1, side2, side3]

  def getSides(self) -> list[float]:
    """
    Get all three sides of triangle

    Returns:
      three sides of triangle
    """
    return self.__sides


  def setSide(self, value: float, num: int) -> None:
    """
    sets the value to certain side given to us

    Args:
      num: number of side to change. Numbers(1-inf)
      value: number that will change previous
    """
    self.__sides[num-1] = value


class GeometricObject:
  """
  Geometry figure class
  Class contains basic methods and attributes of geometry object
  """
  def __init__(self, color: str = "green", filled: bool = True) -> None:
    """
    Initialize object

    Args:
      color: object color  
      filled: is object filled
    """
    self.__color = color
    self.__filled = filled


  def getColor(self) -> str:
    return self.__color


  def setColor(self, color: str) -> None:
    self.__color = color


  def isFilled(self) -> bool:
    return self.__filled


  def setFilled(self, filled: bool ) -> None:
    self.__filled = filled


  def __str__(self) -> str:
    return f"color: {self.__color} and filled: {self.__filled}"


class Triangle(GeometricObject):
  """
  Triangle figure class
  Class contains methods and attributes related to Triangle and basic GeometricObject
  """
  def __init__(self, side1: float = 1, side2: float = 1, side3:float = 1) -> None:
    """
    Initialize object

    Args:
      side1: first side of triangle  
      side2: second side of triangle  
      side3: third side of triangle  
    """
    super().__init__()

    self.__side1 = side1
    self.__side2 = side2
    self.__side3 = side3
    self.__sides = [self.__side1, self.__side2, self.__side3]


  def getSides(self) -> list[float]:
    """
    Get all three sides of triangle

    Returns:
      three sides of triangle
    """
    return self.__sides


  def setSide(self, value: float, num: int) -> None:
    """
    sets the value to certain side given to us

    Args:
      num: number of side to change. Numbers(1-inf)
      value: number that will change previous
    """
    self.__sides[num-1] = value


  def getPerimeter(self) -> float:
    return sum(self.__sides)


  def getArea(self) -> float:
    halfPerimeter = self.getPerimeter() / 2
    area = halfPerimeter
    
    for side in self.__sides:
      if side <= 0:
        raise TriangleError("side cannot be negative or not exists", *self.__sides)
        
      area *= halfPerimeter - side

    return math.sqrt(area)


  def __str__(self) -> str:
    return f"Triangle: side1 = {self.__side1} side2 = {self.__side2} side3 {self.__side3}\n{super().__str__()}"
    

side1, side2, side3 = map(float, input("Enter sides: ").split())
color = input("Enter color: ")
isFilled = int(input("Wanna fill the triangle (1/0): "))
  
triangle = Triangle(side1, side2, side3)
triangle.setColor(color)
triangle.setFilled(isFilled)

print("-"*40)
print(str(triangle))
  
print("Area:", triangle.getArea())
print("Perimeter:", triangle.getPerimeter())

