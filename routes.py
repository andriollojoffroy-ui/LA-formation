from urllib import request

from fastapi import APIRouter, Request, Form, UploadFile, File
from fastapi.templating import Jinja2Templates
from mailer import envoyer_email

router = APIRouter()
templates = Jinja2Templates(directory="templates")

# Exemple : page de résultat (si tu en as besoin)
@router.get("/result")
def result_page(request: Request):
    return templates.TemplateResponse("section_result.html", {"request": request})

# Exemple : traitement du formulaire de contact
@router.post("/traitement-contact")
async def traitement_contact(
    request: Request,
    nom: str = Form(...),
    email: str = Form(...),
    sujet: str = Form(...),
    message: str = Form(...),
    fichiers: list[UploadFile] = File(None)
):
    print(">>> ROUTE TRAITEMENT-CONTACT APPELÉE")
    
    await envoyer_email(nom, email, sujet, message, fichiers)

    return templates.TemplateResponse("confirmation.html", {"request": request})
