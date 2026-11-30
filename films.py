from tkinter import *
from styles import *
from PIL import Image, ImageTk

root = Tk()
films = open("films.csv", "r", encoding="utf-8")
lignes = films.readlines()
films.close()

def cover(master, image_path):
    image = Image.open(image_path)
    image = image.resize((200, 300))
    photo = ImageTk.PhotoImage(image)
    label = Label(master, image=photo)
    label.image = photo
    return label


def afficher_film(root):
    root.title("Synops'IPS - Sélection de la semaine")
    cadre = creer_fiche(root)
    montrer_fiche(cadre)

    texte(cadre, "SYNOPS'IPS - SÉLECTION DE LA SEMAINE", 20).grid(row=0, column=0, columnspan=4, pady=(15, 20))


   

afficher_film(root)
root.mainloop()


