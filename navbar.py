import tkinter as tk
from tkinter import PhotoImage

app = tk.Tk()
app.title("Hello World")
app.geometry("300x300")
app.config(bg="gray")
app.iconbitmap("cv.ico")
app.mainloop()

#Parametrage Switch
btnEtat = False

#chargement Image Navbar
NavBar = PhotoImage(file=r"C:\Users\chris\Downloads\pycharm\main-menu.png")
CloseIcon = PhotoImage(file=r"C:\Users\chris\Downloads\pycharm\OIP-_94_.png.png")
imgFond =