import requests
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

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