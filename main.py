from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"status": "OK", "mensaje": "Backend Judicial Cloud activo"}

@app.get("/test_eje")
def test_eje():
    try:
        url = "https://eje.juscaba.gob.ar/iol-ui"
        r = requests.get(url, timeout=10)
        return {
            "codigo_http": r.status_code,
            "longitud_html": len(r.text),
            "ok": r.status_code == 200
        }
    except Exception as e:
        return {"error": str(e)}

# ⬇⬇⬇ AGREGÁ ESTE ENDPOINT NUEVO ABAJO ⬇⬇⬇

@app.get("/test_eje_html")
def test_eje_html():
    try:
        url = "https://eje.juscaba.gob.ar/iol-ui"
        r = requests.get(url, timeout=10)
        return {"html": r.text[:5000]}
    except Exception as e:
        return {"error": str(e)}

@app.get("/test_eje_js")
def test_eje_js():
    try:
        url = "https://eje.juscaba.gob.ar/iol-ui/main.6f56d6d428b6db145923.js"
        r = requests.get(url, timeout=15)
        return {"js": r.text[:8000]}  # devolvemos los primeros 8000 caracteres
    except Exception as e:
        return {"error": str(e)}

@app.get("/test_eje_js_range")
def test_eje_js_range(start: int = 0, length: int = 10000):
    try:
        url = "https://eje.juscaba.gob.ar/iol-ui/main.6f56d6d428b6db145923.js"
        r = requests.get(url, timeout=20)
        data = r.text
        
        end = start + length
        fragment = data[start:end]
        
        return {
            "start": start,
            "end": end,
            "fragment_length": len(fragment),
            "fragment": fragment
        }
    except Exception as e:
        return {"error": str(e)}

