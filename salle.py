import os
from tkinter import *
from confirmation import afficher_information
from styles import *
from PIL import Image as PILImage, ImageDraw

BLEU = "#519cff"
BLEU_SURVOL = "#2563eb"
VERT = "#22a559"
STYLE_DISPONIBLE = {"fg_color": BLEU, "hover_color": BLEU_SURVOL}
STYLE_SELECTIONNE = {"fg_color": VERT, "hover_color": VERT}
STYLE_INDISPONIBLE = {"fg_color": GRIS_TEXTE, "hover_color": GRIS_TEXTE}

root = Tk()
root.geometry("1100x720")

letters = ["A", "B", "C", "D", "E", "F", "G", "H", "I"]
selection = []
libres_base = 0

catalogue = open("films.csv", "r", encoding="utf-8")
next(catalogue)
for ligne in catalogue:
    titre, annee, realisateur, genre, duree, main = ligne.strip().split(";")
    print(f"{titre} ({annee}) - {realisateur} - {genre} - {duree} min - Avec : {main}")
catalogue.close()

PRIX = {"soda": 1.0, "popcorn": 1.50, "ticket": 2.0}
quantites = {"soda": 0, "popcorn": 0, "ticket": 0}

display = StringVar(value="Aucune place sélectionnée")
var_libres = StringVar(value="")
var_soda = StringVar(value="Soda : 0")
var_popcorn = StringVar(value="Popcorn : 0")
var_total = StringVar(value="Total : 0.00 €")
suivant = None
image_affiche = None


def choix(siege, place):
    if place not in selection:
        selection.append(place)
        siege.configure(**STYLE_SELECTIONNE)
    else:
        selection.remove(place)
        siege.configure(**STYLE_DISPONIBLE)

    var_libres.set(f"{libres_base - len(selection)} places libres")

    if len(selection) == 0:
        display.set("Aucune place sélectionnée")
        suivant.configure(state="disabled")
        var_total.set(f"Total : 0.00 €")
    else:
        titre = "Place sélectionnée" if len(selection) == 1 else "Places sélectionnées"
        display.set(f"{titre} : {', '.join(selection)}")
        suivant.configure(state="normal")
        quantites["ticket"] = len(selection)
        prix = quantites["ticket"]*PRIX["ticket"]
        var_total.set(f"Total : {prix:.2f} €")


def get_prix():
    return sum(quantites[p] * PRIX[p] for p in quantites)


def modifier(produit, delta):
    quantites[produit] = max(0, quantites[produit] + delta)
    var_soda.set(f"Soda : {quantites['soda']}")
    var_popcorn.set(f"Popcorn : {quantites['popcorn']}")
    var_total.set(f"Total : {get_prix():.2f} €")


def lire_indisponibles():
    try:
        with open("indisponible.csv", "r", encoding="utf-8") as f:
            contenu = f.read()
    except FileNotFoundError:
        return set()
    return {p.strip() for p in contenu.replace("\n", ",").split(",") if p.strip()}


def creer_affiche(largeur=170, hauteur=230):
    if os.path.exists("affiche.png"):
        img = PILImage.open("affiche.png").convert("RGB").resize((largeur, hauteur))
    else:
        img = PILImage.new("RGB", (largeur, hauteur), GRIS_CLAIR)
        dessin = ImageDraw.Draw(img)
        dessin.text((largeur // 2, hauteur // 2 - 20), "AFFICHE", fill=NOIR, anchor="mm")
    return CTkImage(light_image=img, size=(largeur, hauteur))


def bloc_info(parent, titre, valeur, detail=None):
    bloc = Frame(parent, bg=NOIR)
    bloc.pack(fill="x", padx=25, pady=(0, 14))
    Frame(bloc, bg=GRIS_FONCE, height=1).pack(fill="x", pady=(0, 10))
    texte(bloc, titre, 10, "", GRIS_CLAIR, NOIR).pack(anchor="w")
    texte(bloc, valeur, 14, "bold", BLANC, NOIR).pack(anchor="w", pady=(2, 0))
    if detail:
        texte(bloc, detail, 9, "", GRIS_CLAIR, NOIR).pack(anchor="w", pady=(2, 0))


def legende(parent, couleur, libelle):
    ligne = Frame(parent, bg=BLANC)
    Frame(ligne, bg=couleur, width=16, height=16).pack(side="left", padx=(0, 6))
    texte(ligne, libelle, 10, "", NOIR, BLANC).pack(side="left")
    return ligne


def dessiner_ecran(parent):
    toile = Canvas(parent, width=560, height=44, bg=BLANC, highlightthickness=0)
    toile.create_line(10, 10, 160, 26, 270, 28, smooth=True, width=4, fill=GRIS_CLAIR)
    toile.create_line(270, 28, 430, 26, 550, 10, smooth=True, width=4, fill=GRIS_CLAIR)
    toile.create_text(280, 15, text="ÉCRAN", fill=GRIS_TEXTE, font=police(11, "bold"))
    return toile


def afficher_salle(root):
    global suivant, libres_base, image_affiche

    root.title("Synops'IPS - Salle")
    conteneur = Frame(root, bg=BLANC)
    conteneur.place(relx=0, rely=0, relwidth=1, relheight=1)

    lateral = Frame(conteneur, bg=NOIR, width=290)
    lateral.pack(side="left", fill="y")
    lateral.pack_propagate(False)

    image_affiche = creer_affiche()
    CTkLabel(lateral, text="", image=image_affiche, bg_color=NOIR).pack(pady=(40, 20))

    titre_film = texte(lateral, "Nom du film", 14, "bold", BLANC, NOIR)
    titre_film.configure(wraplength=250, justify="center")
    titre_film.pack(padx=20)
    texte(lateral, "IPSA Ivry-sur-Seine", 11, "", GRIS_CLAIR, NOIR).pack(pady=(6, 30))

    bloc_info(lateral, "Cinéma", "Ariane - Amphithéâtre")
    bloc_info(lateral, "Date", "date")
    bloc_info(lateral, "Séance", "debut", "Fin prévue à fin")

    principal = Frame(conteneur, bg=BLANC, padx=30, pady=20)
    principal.pack(side="left", fill="both", expand=True)

    entete_principal = Frame(principal, bg=BLANC)
    entete_principal.pack(fill="x")
    texte(entete_principal, "SALLE 12 - ARIANE AMPHITHÉÂTRE", 9, "bold", GRIS_FONCE).pack(
        side="left")
    texte(entete_principal, "CAPACITÉ : 112 PLACES", 9, "bold", GRIS_FONCE).pack(side="right")

    texte(principal, "Sélectionnez vos places", 24).pack(pady=(15, 2))
    compteur = texte(principal, "", 11, "", GRIS_TEXTE)
    compteur.configure(textvariable=var_libres)
    compteur.pack(pady=(0, 12))

    panneau = Frame(principal, bg=BLANC, highlightthickness=1,
                    highlightbackground=GRIS_CLAIR, padx=25, pady=20)
    panneau.pack()

    salle = cadre_vide(panneau)
    salle.pack()

    indisponibles = lire_indisponibles()
    libres_base = 0
    for i in range(14):
        for r, c in enumerate(letters[:8]):
            code = c + str(i)
            siege = bouton_siege(salle)
            siege.configure(**STYLE_DISPONIBLE)
            siege.configure(command=lambda s=siege, p=code: choix(s, p))
            siege.grid(row=r, column=i, padx=2, pady=2)
            if code in indisponibles:
                siege.configure(state="disabled", **STYLE_INDISPONIBLE)
            else:
                libres_base += 1

    var_libres.set(f"{libres_base} places libres")

    dessiner_ecran(panneau).pack(pady=(20, 0))

    cadre_selection, e5 = champ_texte(principal, largeur=40)
    e5.configure(textvariable=display, font=police(10, font="Arial"))
    cadre_selection.pack(pady=(15, 0))

    extras = cadre_vide(principal)
    extras.pack(pady=(15, 0))

    pastille(extras, "Un petit extra ?").grid(row=0, column=0, columnspan=4, pady=(0, 8))

    lignes = [("soda", "Ajouter un soda", var_soda),
              ("popcorn", "Ajouter du popcorn", var_popcorn)]

    for n, (produit, libelle, var) in enumerate(lignes, start=1):
        bouton_rond(extras, "-", lambda p=produit: modifier(p, -1)).grid(
            row=n, column=0, padx=4, pady=4)
        pastille(extras, libelle).grid(row=n, column=1, padx=4, pady=4)
        bouton_rond(extras, "+", lambda p=produit: modifier(p, +1)).grid(
            row=n, column=2, padx=4, pady=4)
        pastille(extras, variable=var).grid(row=n, column=3, padx=(8, 0), pady=4)

    pastille(extras, variable=var_total).grid(
        row=3, column=0, columnspan=4, pady=(10, 0))

    pied = Frame(principal, bg=BLANC)
    pied.pack(side="bottom", fill="x")

    cle = Frame(pied, bg=BLANC)
    cle.pack(side="left")
    legende(cle, VERT, "Mes places").pack(side="left", padx=(0, 18))
    legende(cle, BLEU, "Places libres").pack(side="left", padx=(0, 18))
    legende(cle, GRIS_TEXTE, "Places occupées").pack(side="left")

    def aller_confirmation():
        conteneur.place_forget()
        afficher_information(root, selection, f"{get_prix():.2f} €")

    suivant = bouton_suivant(pied, "Suivant", lambda: aller_confirmation())
    suivant.pack(side="right")


afficher_salle(root)
root.mainloop()
