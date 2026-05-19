from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from routes import router

app = FastAPI()

# Servir les fichiers statiques (CSS, JS, images, contenus)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Dossier des templates HTML
templates = Jinja2Templates(directory="templates")

# Page d'accueil
@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

# Inclusion des routes APRES la création de app
app.include_router(router)