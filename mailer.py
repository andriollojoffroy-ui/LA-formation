import smtplib
from email.message import EmailMessage

async def envoyer_email(nom, email, sujet, message, fichiers=None):
    msg = EmailMessage()

    # Sujet
    msg["Subject"] = f"[Contact L.A FORMATION] {sujet}"
    msg["From"] = "andriollo.joffroy@gmail.com"
    msg["To"] = "andriollo.joffroy@gmail.com"

    # Corps du message
    contenu = f"""
Nouveau message depuis le formulaire de contact :

Nom : {nom}
Email : {email}
Sujet : {sujet}

Message :
{message}
"""
    msg.set_content(contenu)

    # Pièces jointes
    if fichiers:
        for fichier in fichiers:
            contenu_fichier = await fichier.read()
            msg.add_attachment(
                contenu_fichier,
                maintype="application",
                subtype="octet-stream",
                filename=fichier.filename
            )

    # Envoi SMTP
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login("andriollo.joffroy@gmail.com", "whkq bdci xnen lzgh")
        smtp.send_message(msg)