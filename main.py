import html
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.requests import Request

app = FastAPI()

templates = Jinja2Templates(directory=".")

@app.api_route("/", methods=["GET"], response_class=HTMLResponse)
async def inicio(request: Request):
    return templates.TemplateResponse("main.html", {"request": request})

@app.api_route("/vulnerable", methods=["GET", "POST"], response_class=HTMLResponse)
async def formulario_vulnerable(request: Request, usuario: str = Form(None)):
    return templates.TemplateResponse("vulnerable.html", {"request": request, "usuario": usuario or None})

@app.api_route("/no-vulnerable-v1", methods=["GET", "POST"], response_class=HTMLResponse)
async def formulario_no_vulnerable_v1(request: Request, usuario: str = Form(None)):
    return templates.TemplateResponse("no-vulnerable-v1.html", {"request": request, "usuario": usuario or None})

@app.api_route("/no-vulnerable-v2", methods=["GET", "POST"], response_class=HTMLResponse)
async def formulario_no_vulnerable_v2(request: Request, usuario: str = Form(None)):
    try:
        usuario_sanitizado = html.escape(usuario)
    except:
        usuario_sanitizado = None
    return templates.TemplateResponse("no-vulnerable-v2.html", {"request": request, "usuario": usuario_sanitizado or None})
