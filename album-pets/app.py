import os
from fastapi import FastAPI, Request, File, UploadFile
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI(title="Álbum de Fotos dos Pets")

# Garante que a pasta de uploads exista
UPLOAD_DIR = "static/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Configura arquivos estáticos e templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    # Lista todas as fotos salvas na pasta de uploads
    fotos = os.listdir(UPLOAD_DIR)
    # Filtra para garantir que são imagens básicas
    fotos = [f for f in fotos if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.webp'))]
    
    return templates.TemplateResponse("index.html", {"request": request, "fotos": fotos})

@app.post("/upload")
async def upload_foto(file: UploadFile = File(...)):
    if file.filename:
        # Substitui espaços no nome do arquivo para evitar problemas na URL
        filename = file.filename.replace(" ", "_")
        filepath = os.path.join(UPLOAD_DIR, filename)
        
        # Salva o arquivo no disco
        with open(filepath, "wb") as buffer:
            buffer.write(await file.read())
            
    return RedirectResponse(url="/", status_code=303)