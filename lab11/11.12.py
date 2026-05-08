"""
    source 11.12.py

    **11.12 (Tkinter: a group of clocks) Write a program that displays four clocks, as shown in
    Figure 12.24.

    author Protasenya Yulian
    email nasamalashfreak@gmail.com
    version 2025.2.2(EAP) 18.09.2025
    group 10701325
"""
"""
    SimpleClock (tk.Canvas)
    
    - __radius: float
    - __x0: float
    - __y0: float
    - __dHour: float
    - __dMinute: float
    - __dSecond: float
    - __hArrow: int
    - __mArrow: int
    - __sArrow: int
    - __hours: int
    - __minutes: int
    - __seconds: int
    
    + __init__(root, radius, initialTime)
    + setTime(formatedString)
    - _findArrowEnd(angle, length)
    - _updateArrow(arrow, angle, length)
    - _updateArrows()
    
    
            ▲
            |
            |
    SimpleClockApp (tk.Tk)
    
    - title: str (window title)
    - geometry: str
    - clocksFrame: Frame
    
    + __init__()
    
    
            ▲
            |
            |
    tk.Tk / tk.Canvas (library base classes)
"""
import tkinter as tk
import math


class SimpleClock(tk.Canvas):
    """
    A simple clock class
    Subclass of Canvas that creates a working clock on window
    """

    def __init__(self, root, radius: float, initialTime: str = "00:00:00") -> None:
        """
        Initialize clock widget

        Args:
            root: master window
            radius: radius of created Clock
            initialTime: formated string. format: "HH.MM.SS"
        """

        self.__radius = radius
        diameter = self.__radius * 2
        x, y = diameter - 1, diameter - 1  # coords relative to circle
        self.__x0, self.__y0 = self.__radius, self.__radius
        super().__init__(root, width=diameter, height=diameter, highlightthickness=0)

        # Draw clock face
        self.create_oval(0, y, x, 0)
        self.create_oval(self.__x0 - 1, self.__y0 - 1, self.__x0 + 1, self.__y0 + 1)

        # Draw hour markers
        dMarkers = 0.14 * radius
        self.create_text(x - dMarkers, self.__y0, text="3")
        self.create_text(self.__x0, y - dMarkers, text="6")
        self.create_text(dMarkers, self.__y0, text="9")
        self.create_text(self.__x0, dMarkers, text="12")

        # Initialize arrows
        self.__dHour = 0.28 * self.__radius
        self.__dMinute = 0.4 * self.__radius
        self.__dSecond = 0.6 * self.__radius

        self.__hArrow = self.create_line(self.__x0, self.__y0, self.__x0, self.__dHour, tags="hArrow")
        self.__mArrow = self.create_line(self.__x0, self.__y0, self.__x0, self.__dMinute, tags="mArrow")
        self.__sArrow = self.create_line(self.__x0, self.__y0, self.__x0, self.__dSecond, tags="sArrow")

        self.setTime(initialTime)

    def _findArrowEnd(self, angle: float, length: float) -> tuple[float, float]:
        """
        Calculate the endpoint of an arrow given angle and length

        Args:
            angle: the angle(in degrees) by which the arrow will be turned
            length: length of an arrow

        Returns:
            (x, y) coordinates of an arrow end
        """

        angle = math.radians(angle)
        x = self.__x0 + length * math.cos(angle)
        y = self.__y0 - length * math.sin(angle)
        return x, y

    def _updateArrow(self, arrow, angle: float, length: float) -> None:
        """
        Update an arrow positon inside the clock

        Args:
            arrow: Canvas object that represent an clock arrow
            angle: the angle(in degrees) by which the arrow will be turned
            length: length of an arrow
        """

        x, y = self._findArrowEnd(angle, length)
        self.coords(arrow, self.__x0, self.__y0, x, y)

    def _updateArrows(self) -> None:
        """Update an arrows positon inside the clock"""
        hAngle = 90 - (self.__hours * 30 + self.__minutes * 0.5)
        mAngle = 90 - self.__minutes * 6
        sAngle = 90 - self.__seconds * 6

        self._updateArrow(self.__hArrow, hAngle, self.__dHour)
        self._updateArrow(self.__mArrow, mAngle, self.__dMinute)
        self._updateArrow(self.__sArrow, sAngle, self.__dSecond)

    def setTime(self, formatedString: str) -> None:
        """
        Set the given time

        Args:
            formatedString: string format "HH.MM.SS"
        """

        self.__hours, self.__minutes, self.__seconds = map(int, formatedString.split(":"))
        self._updateArrows()


class SimpleClockApp(tk.Tk):
    """
    Simple Class used for running application that contains a simple clock
    App contains multiple clocks
    """

    def __init__(self):
        super().__init__()

        self.title("Clocks")
        self.geometry("600x150+760+250")
        self.resizable(False, False)

        time = "07:15:29"
        clocksFrame = tk.Frame(self)
        clocksFrame.pack(expand=True, fill="both")

        for i in range(4):
            clockFrame = tk.Frame(clocksFrame)
            clockFrame.grid(row=0, column=i, padx=20, pady=20)

            clock = SimpleClock(clockFrame, 50, time)
            clock.pack()

            label = tk.Label(clockFrame, text=time)
            label.pack()

        self.mainloop()


SimpleClockApp()
