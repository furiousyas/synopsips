import smtplib
from email.message import EmailMessage

ADRESSE = "ykebox2017@gmail.com"
MOT_DE_PASSE = "kklt qgiw rsdk infq"
DESTINATAIRE = "yasmina.kifouche@gmail.com"

message = EmailMessage()
message.set_content("Test")
message["Subject"] = "Test"
message["From"] = ADRESSE
message["To"] = DESTINATAIRE

server = smtplib.SMTP("smtp.gmail.com", 587, timeout=15)
server.set_debuglevel(1)
server.starttls()
server.login(ADRESSE, MOT_DE_PASSE)
server.send_message(message)
server.quit()
print("Mail envoyé")
