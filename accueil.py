from customtkinter import *
from tkinter import *
from styles import *


def afficher_accueil(root):
    root.title("Synops'IPS - Accueil")
    cadre = creer_fiche(root, 0, 0)
    montrer_fiche(cadre)

    main_button= bouton_gris(cadre, "Voir la sélection de la semaine", commande = None)
    main_button.grid(row = 0, column = 0)



