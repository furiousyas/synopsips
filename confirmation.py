from tkinter import *
from tkinter import ttk
from styles import *
import qrcode

VERT = "#22a559"
GENRES = ["Homme", "Femme", "Autre"]
CURSUS = ["Ingénieur", "Bachelor"]
NIVEAU_ING = ["Aéro 1", "Aéro 2", "Aéro 3", "Aéro 4", "Aéro 5"]
NIVEAU_BACH = ["Bachelor 1", "Bachelor 2", "Bachelor 3"]

def pointilles(cadre, ligne, taille=8):
    texte(cadre, "-" * 62, taille, "", GRIS_TEXTE).grid(
        row=ligne, column=0, columnspan=2, pady=4)

def generer_qr(nom, prenom, mail, places):
    contenu = nom + ";" + prenom + ";" + mail + ";" + ",".join(places)
    image = qrcode.make(contenu)
    image.save(f"ticket_{nom}_{prenom}.png")
    return image

def ajouter_places_indisponibles(places):
    with open("indisponible.csv", "a", encoding="utf-8") as f:
        for place in places:
            f.write(f"\n{place}")
    f.close()

def ajouter_client(nom, prenom, mail, age, genre, cursus, niveau, places, total):
    with open("clients.csv", "a", encoding="utf-8") as f:
        f.write(f"{nom};{prenom};{mail};{age};{genre};{cursus};{niveau};{','.join(places)};{total}\n")
    f.close()

import smtplib
from email.message import EmailMessage

def envoyer(contenu, sujet, destinataire, fichier):
    server = smtplib.SMTP("smtp.gmail.com", 587, timeout=10)
    server.starttls()
    server.login(
                "ykebox2017@gmail.com",
                "kklt qgiw rsdk infq"
            )
    message = EmailMessage()  
    message.set_content(contenu)  
    message['Subject'] = sujet 
    message['From'] = 'ykebox2017@gmail.com' 
    message['To'] = destinataire

    with open(fichier, "rb") as f:
        message.add_attachment(f.read(), maintype="image", subtype="png", filename=fichier)

    try:
        server.send_message(message)
        server.quit()
    except Exception as erreur:
        return str(erreur)
    return None
    


def afficher_information(root, choix_final, total):
    root.title("Synops'IPS - Finalisation de la commande")
    cadre = creer_fiche(root, 25, 20)

    entete(cadre, "COORDONNEES")

    texte(cadre, "FINALISATION DE LA COMMANDE", 20).grid(row=1, column=0, columnspan=2, pady=(20, 5))
    pointilles(cadre,2)

    etiquette(cadre, "NOM").grid(row=3, column=0, columnspan=2, sticky="w")
    cadre_nom, e_nom = champ(cadre, largeur=35)
    cadre_nom.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(3, 8))

    etiquette(cadre, "PRENOM").grid(row=5, column=0, columnspan=2, sticky="w")
    cadre_prenom, e_prenom = champ(cadre, largeur=35)
    cadre_prenom.grid(row=6, column=0, columnspan=2, sticky="ew", pady=(3, 8))

    etiquette(cadre, "GENRE :").grid(row=7, column=0, sticky="w")
    etiquette(cadre, "ÂGE :").grid(row=7, column=1, sticky="w", padx=(10, 0))

    cb_genre = ttk.Combobox(cadre, values=GENRES, font=police(10, font="Arial"),
                      width=12, state="readonly")
    cb_genre.set(GENRES[0])
    cb_genre.grid(row=8, column=0, sticky="ew", pady=(3, 8), ipady=5)

    cadre_age, e_age = champ(cadre, largeur=5)
    cadre_age.grid(row=8, column=1, sticky="ew", pady=(3, 8), padx=(10, 0))

    etiquette(cadre, "CLASSE :").grid(row=9, column=0, sticky="w")
    cb_cursus = ttk.Combobox(cadre, values=CURSUS, font=police(10, font="Arial"), width=12, state="readonly")
    cb_cursus.set("Choisi ton cursus")
    cb_cursus.grid(row=10, column=0, sticky="ew",columnspan=2, pady=(3, 8), ipady=5)

    cb_niveau = ttk.Combobox(cadre, values=[], font=police(10, font="Arial"), width=12, state="readonly")
    cb_niveau.grid(row=11, column=0, sticky="ew", columnspan=2, pady=(3, 8), ipady=5)

    def maj_niveau(event=None):
        if cb_cursus.get() == "Ingénieur":
            cb_niveau.config(values=NIVEAU_ING)
            cb_niveau.set("Aéro 1")
        elif cb_cursus.get() == "Bachelor":
            cb_niveau.config(values=NIVEAU_BACH)
            cb_niveau.set("Bachelor 1")

    cb_cursus.bind("<<ComboboxSelected>>", maj_niveau)

    
    

    etiquette(cadre, "ADRESSE MAIL :").grid(row=12, column=0, columnspan=2, sticky="w")
    cadre_mail, e_mail = champ(cadre)
    cadre_mail.grid(row=13, column=0, columnspan=2, sticky="ew", pady=(3, 8))

    etiquette(cadre, "PLACES SELECTIONNEES :").grid(row=14, column=0, sticky="w")
    cadre_places, e_place = champ_texte(cadre, choix_final, largeur=12)
    e_place.configure(font=police(10, font="Arial"))
    cadre_places.grid(row=15, column=0, columnspan=2, sticky="ew", pady=(3, 8))

    etiquette(cadre, "TOTAL A REGLER :").grid(row=16, column=0, sticky="w")
    cadre_places, e_total = champ_texte(cadre, total, largeur=12)
    e_total.configure(font=police(10, font="Arial"))
    cadre_places.grid(row=17, column=0, columnspan=2, sticky="ew", pady=(3, 8))

    pointilles(cadre, 18)

    message = texte(cadre, "", 10, couleur=ROUGE)
    message.grid(row=19, column=0, columnspan=2, pady=(0, 5))

    def valider():
        nom = e_nom.get().strip()
        prenom = e_prenom.get().strip()
        mail = e_mail.get().strip()
        age = e_age.get().strip()
        total = e_total

        if nom == "" or prenom == "":
            message.config(text="Le nom ou le prénom est vide.", fg=ROUGE)
            return
        elif "@" not in mail or "." not in mail.split("@")[-1]:
            message.config(text="Adresse mail invalide.", fg=ROUGE)
            return
        elif not age.isdigit() or int(age) < 5 or int(age) > 120:
            message.config(text="Âge invalide (entre 5 et 199).", fg=ROUGE)
            return

        generer_qr(nom, prenom, mail, choix_final)
        texte_mail = f"Bonjour {prenom} {nom},\n\nMerci pour votre réservation. Vous trouverez ci-joint votre ticket au format QR code.\n\nIl vous restera à régler la somme de {total} \n\nCordialement,\nL'équipe Synops'IPS"
        erreur = envoyer(texte_mail, "Confirmation de réservation", mail, f"ticket_{nom}_{prenom}.png")

        if erreur is None:
            message.config(text="Réservation confirmée, mail envoyé.", fg=VERT)
            ajouter_places_indisponibles(choix_final)
            ajouter_client(nom, prenom, mail, age, cb_genre.get(), cb_cursus.get(), cb_niveau.get(), choix_final, total)
            root.destroy
        else:
            message.config(text="Mail non envoyé : " + erreur, fg=ROUGE)


    bouton_gris(cadre, "RETOUR", root.destroy, taille=9).grid(
            row=20, column=0, sticky="ew", ipady=3, padx=(0, 4))
    bouton_final(cadre, "CONFIRMER", valider, taille=9).grid(
        row=20, column=1, sticky="ew", ipady=3, padx=(4, 0))

    montrer_fiche(cadre) 
