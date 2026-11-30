from tkinter import *
from customtkinter import *

BLANC = "#ffffff"
NOIR = "#242321"
GRIS_FONCE = "#343438"
GRIS_SURVOL = "#626269"
GRIS_TEXTE = "#77736c"
GRIS_CLAIR = "#aaa49a"
ROUGE = "#ca0707"
POLICE = "Courier New"
STYLE_DISPONIBLE = {"fg_color": "red"}
STYLE_SELECTIONNE = {"fg_color": "green"}

def afficher_page(supp, ajout):
    supp.pack_forget()
    ajout.pack(fill="both", expand=True)

def police(taille, style="", font=POLICE):
    if style == "":
        return (font, taille)
    return (font, taille, style)


def creer_fiche(f, marge_x=30, marge_y=25):
    return Frame(f, bg=BLANC, padx=marge_x, pady=marge_y)


def montrer_fiche(cadre):
    cadre.update_idletasks()
    cadre.place(relx=0.5, rely=0.5, anchor="center")
    cadre.update()


def texte(parent, contenu, taille=9, style="bold", couleur=NOIR, fond=BLANC):
    return Label(parent, text=contenu, bg=fond, fg=couleur, font=police(taille, style))


def etiquette(parent, contenu):
    return Label(parent, text=contenu, bg=BLANC, fg=NOIR)


def bouton(parent, contenu, commande, taille, fond, couleur, fond_survol, couleur_survol):
    b = Button(parent, text=contenu, command=commande,
               bg=fond, fg=couleur,
               activebackground=fond_survol, activeforeground="white",
               font=police(taille, "bold"),
               relief="flat", bd=0, cursor="hand2")
    b.bind("<Enter>", lambda e: b.config(bg=fond_survol, fg=couleur_survol))
    b.bind("<Leave>", lambda e: b.config(bg=fond, fg=couleur))
    return b


def bouton_final(parent, contenu, commande, taille=11):
    return bouton(parent, contenu, commande, taille, NOIR, "white", GRIS_SURVOL, "white")


def bouton_gris(parent, contenu, commande, taille=10):
    return bouton(parent, contenu, commande, taille, GRIS_SURVOL, BLANC, GRIS_TEXTE, "white")


def champ(parent, cache=False, largeur=None, taille=10):
    cadre_blanc = Frame(parent, bg="white", highlightthickness=1, highlightbackground=GRIS_CLAIR)
    saisie = Entry(cadre_blanc, font=police(taille, font="Arial"), bd=0)
    if cache:
        saisie.config(show="*")
    if largeur is not None:
        saisie.config(width=largeur)
    saisie.pack(side="left", fill="x", expand=True, ipady=6, padx=8, pady=2)
    return cadre_blanc, saisie

def champ_texte(parent, contenu="", largeur=None, taille=10):
    cadre_blanc = Frame(parent, bg="white", highlightthickness=1, highlightbackground=GRIS_CLAIR)
    etiquette_texte = Label(cadre_blanc, text=contenu, font=police(taille),
                            bg="white", fg=NOIR, anchor="w")
    if largeur is not None:
        etiquette_texte.config(width=largeur)
    etiquette_texte.pack(side="left", fill="x", expand=True, ipady=6, padx=8, pady=2)
    return cadre_blanc, etiquette_texte


def entete(cadre, texte_gauche, texte_droite=None, colonnes=2):
    texte(cadre, texte_gauche, taille=9, couleur=GRIS_FONCE).grid(
        row=0, column=0, sticky="w")
    if texte_droite:
        texte(cadre, texte_droite, taille=9, couleur=GRIS_FONCE).grid(
            row=0, column=colonnes - 1, sticky="e")


def pied_de_page(cadre, ligne, colonnes=2):
    texte(cadre, "TICKET", 8, "", GRIS_TEXTE).grid(
        row=ligne, column=0, columnspan=colonnes, pady=(15, 0))


def cadre_vide(parent):
    return creer_fiche(parent, 0, 0)


def bouton_siege(parent):
    return CTkButton(parent, text="", width=22, height=22, corner_radius=5,
                     bg_color=BLANC, **STYLE_DISPONIBLE)


def bouton_rond(parent, symbole, commande):
    return CTkButton(parent, text=symbole, width=30, height=30, corner_radius=15,
                     fg_color=NOIR, hover_color=GRIS_SURVOL, text_color=BLANC,
                     bg_color=BLANC, font=police(12, "bold"), command=commande)


def pastille(parent, contenu="", variable=None):
    return CTkLabel(parent, text=contenu, textvariable=variable,
                    corner_radius=12, height=26,
                    fg_color=GRIS_CLAIR, text_color=NOIR,
                    bg_color=BLANC, font=police(11, "bold"))


def bouton_suivant(parent, contenu, commande):
    return CTkButton(parent, text=contenu, width=140, height=36, corner_radius=18,
                     fg_color=NOIR, hover_color=GRIS_SURVOL, text_color=BLANC,
                     bg_color=BLANC, font=police(11, "bold"),
                     command=commande, state="disabled")