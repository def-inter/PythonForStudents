"""
    source 12.15.py

    **12.15 ( Tkinter : адресная книга ) Перепишите пример адресной книги из раздела
13.11, внеся следующие улучшения, как показано на рисунке 12.13:
    (а) Добавьте новую кнопку с именем «Update». Нажатие на нее позволяет
    пользователю обновить адрес, который отображается в данный момент.
    (б) Добавьте метку под кнопками для отображения текущего
    местоположения адреса и общего количества адресов в списке.
    (c) Реализация незавершенного processPrevious и processLast методы в
    листинге 12.19.

    author Protasenya Yulian
    email nasamalashfreak@gmail.com
    version 2025.2.2(EAP) 18.09.2025
    group 10701325
"""

import pickle
import os.path
from tkinter import *
import tkinter.messagebox


class Address:
    def __init__(self, name, street, city, state, zip):
        self.name = name
        self.street = street
        self.city = city
        self.state = state
        self.zip = zip


class AddressBook:
    def __init__(self):
        window = Tk()
        window.title("AddressBook")
        window.geometry("350x130")

        self.nameVar = StringVar()
        self.streetVar = StringVar()
        self.cityVar = StringVar()
        self.stateVar = StringVar()
        self.zipVar = StringVar()

        frame1 = Frame(window)
        frame1.pack()
        Label(frame1, text="Name").grid(row=1, column=1, sticky=W)
        Entry(frame1, textvariable=self.nameVar, width=40).grid(row=1, column=2)

        frame2 = Frame(window)
        frame2.pack()
        Label(frame2, text="Street").grid(row=1, column=1, sticky=W)
        Entry(frame2, textvariable=self.streetVar, width=40).grid(row=1, column=2)

        frame3 = Frame(window)
        frame3.pack()
        Label(frame3, text="City", width=5).grid(row=1, column=1, sticky=W)
        Entry(frame3, textvariable=self.cityVar).grid(row=1, column=2)
        Label(frame3, text="State", width=5).grid(row=1, column=3, sticky=W)
        Entry(frame3, textvariable=self.stateVar, width=5).grid(row=1, column=4)
        Label(frame3, text="ZIP", width=5).grid(row=1, column=5, sticky=W)
        Entry(frame3, textvariable=self.zipVar, width=5).grid(row=1, column=6)

        frame4 = Frame(window)
        frame4.pack()
        Button(frame4, text="Add", command=self.processAdd).grid(row=1, column=1)
        Button(frame4, text="First", command=self.processFirst).grid(row=1, column=2)
        Button(frame4, text="Next", command=self.processNext).grid(row=1, column=3)
        Button(frame4, text="Previous", command=self.processPrevious).grid(row=1, column=4)
        Button(frame4, text="Last", command=self.processLast).grid(row=1, column=5)
        Button(frame4, text="Update", command=self.processUpdate).grid(row=1, column=6)

        self.statusVar = StringVar()
        Label(window, textvariable=self.statusVar, anchor=W).pack(fill=X)

        self.addressList = self.loadAddress()
        self.current = 0

        if len(self.addressList) > 0:
            self.setAddress()
        else:
            self.updateStatus()

        window.mainloop()

    def saveAddress(self):
        outfile = open("address.dat", "wb")
        pickle.dump(self.addressList, outfile)
        outfile.close()

    def loadAddress(self):
        if not os.path.isfile("address.dat"):
            return []

        try:
            infile = open("address.dat", "rb")
            addressList = pickle.load(infile)
        except EOFError:
            addressList = []

        infile.close()
        return addressList

    def processAdd(self):
        address = Address(
            self.nameVar.get(),
            self.streetVar.get(),
            self.cityVar.get(),
            self.stateVar.get(),
            self.zipVar.get()
        )
        self.addressList.append(address)
        self.current = len(self.addressList) - 1
        self.saveAddress()
        self.setAddress()

    def processFirst(self):
        if len(self.addressList) > 0:
            self.current = 0
            self.setAddress()

    def processNext(self):
        if self.current < len(self.addressList) - 1:
            self.current += 1
            self.setAddress()

    def processPrevious(self):
        if self.current > 0:
            self.current -= 1
            self.setAddress()

    def processLast(self):
        if len(self.addressList) > 0:
            self.current = len(self.addressList) - 1
            self.setAddress()

    def processUpdate(self):
        if len(self.addressList) > 0:
            self.addressList[self.current].name = self.nameVar.get()
            self.addressList[self.current].street = self.streetVar.get()
            self.addressList[self.current].city = self.cityVar.get()
            self.addressList[self.current].state = self.stateVar.get()
            self.addressList[self.current].zip = self.zipVar.get()
            self.saveAddress()
            self.updateStatus()

    def setAddress(self):
        self.nameVar.set(self.addressList[self.current].name)
        self.streetVar.set(self.addressList[self.current].street)
        self.cityVar.set(self.addressList[self.current].city)
        self.stateVar.set(self.addressList[self.current].state)
        self.zipVar.set(self.addressList[self.current].zip)
        self.updateStatus()

    def updateStatus(self):
        total = len(self.addressList)
        if total == 0:
            self.statusVar.set("No addresses")
        else:
            self.statusVar.set(
                f"current address index: {self.current + 1} / number of addresses: {total}"
            )


AddressBook()