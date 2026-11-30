from tkinter import *
from PIL import Image, ImageTk
from accueil import afficher_accueil


root = Tk()
root.state("zoomed")
root.title("Bobin'IPS")

largeur = root.winfo_screenwidth()
hauteur = root.winfo_screenheight()

image = Image.open("fond_accueil.png")
image = image.resize((largeur, hauteur))

fond = ImageTk.PhotoImage(image)

image_fond = Label(root, image=fond, bd=0)
image_fond.place(x=0, y=0, relwidth=1, relheight=1)
image_fond.lower()

afficher_accueil(root)


root.mainloop()
