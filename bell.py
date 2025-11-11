import tkinter as tk
from tkinter import *
from tkinter.messagebox import askyesno, showwarning, showinfo

fenetre = tk.Tk()
fenetre.title("Hello World")
fenetre.minsize(900, 1000)

#Creation of menu
mainmenu = tk.Menu(fenetre)
menu1 = tk.Menu(mainmenu)
menu1.add_command(label="New")
menu1.add_command(label="Open")
menu1.add_command(label="Save")


menu2 = tk.Menu(mainmenu)
menu2.add_command(label="Cut")
menu2.add_command(label="Copy")
menu2.add_command(label="Paste")

menu3 = tk.Menu(mainmenu)
menu3.add_command(label="Zoom")
menu3.add_command(label="About")
menu3.add_command(label="Exit")

mainmenu.add_cascade(label="File", menu=menu1)
mainmenu.add_cascade(label="Edit", menu=menu2)
mainmenu.add_cascade(label="Tools", menu=menu3)

#Creation of checkbutton
bouton = Checkbutton(fenetre, text="Confirm")
bouton.pack()

#Creation of listbox
liste = Listbox(fenetre)
liste.insert(1,"Python")
liste.insert(2,"HTML")
liste.insert(3,"JavaScript")
liste.insert(4,"C/C++")
liste.insert(5,"GO")
liste.insert(6,"Ruby")
liste.insert(7,"Scala")
liste.insert(8,"PHP")
liste.insert(9,"Java")
liste.insert(10,"C#")
liste.pack()

#creation of button
bouton1 = Button(fenetre,text="Close",command=fenetre.destroy)
bouton1.pack(side=LEFT,padx=5,pady=5)

spinbox = Spinbox(fenetre,from_=10,to=100,width=10)
spinbox.pack(side=LEFT,padx=5,pady=5)


#creation of cursor
valeur = DoubleVar()
echelle = Scale(fenetre,from_=10,to=100,width=10,variable=valeur)
echelle.pack(side=LEFT,padx=5,pady=5)

#delete file message
def supp_fichier():
    if askyesno("Supprimer le fichier","Voulez-vous supprimer le fichier?"):
        showwarning('suppression du fichier','Ce fichier ne peut pas etre supprime')
    else:
        showinfo('Annulation du fichier','Ce fichier non supprime')

bouton = Button(fenetre,text="Fermer",command=supp_fichier)
bouton.pack(side=LEFT,padx=5,pady=5)


#changer l'icone
fenetre.iconbitmap('cv.ico')

#couleur de fond
fenetre.config(background="red")

#inserer une image
can = Canvas(fenetre,width=500,height=880)
img = PhotoImage(file='C:\\Users\\chris\\Downloads\\pycharm\\bell.gif')
can.create_image(0,0,anchor=NW,image=img)
can.pack()
fenetre.config(menu=mainmenu)

fenetre.mainloop()