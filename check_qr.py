import csv
import cv2

def verifier(texte):
    morceaux = texte.split(";")
    if len(morceaux) != 4:
        return False


    with open("clients.csv", "r", encoding="utf-8") as f:
        for ligne in csv.reader(f, delimiter=";"):
            if ligne == morceaux:
                return True
    return False

detecteur = cv2.QRCodeDetector()
camera = cv2.VideoCapture(0)
message = "Presentez un QR code"
couleur = (255, 255, 255)

while True:
    ok, image = camera.read()
    if not ok:
        break

    donnees, points, _ = detecteur.detectAndDecode(image)

    if donnees:
        if verifier(donnees):
            nom = donnees.split(";")[0]
            message = "Commande valide : " + nom
            couleur = (0, 180, 0)
        else:
            message = "Commande introuvable"
            couleur = (0, 0, 255)

    cv2.putText(image, message, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.8, couleur, 2)
    cv2.imshow("Scanner", image)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()