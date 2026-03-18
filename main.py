
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from scraping_pjn import buscar_pjn
from scraping_eje import buscar_eje
from scraping_csjn import buscar_csjn

app = FastAPI(title="Backend Judicial Cloud")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"status": "OK", "mensaje": "Backend Judicial Cloud activo"}

@app.get("/buscar")
def buscar(apellido: str):
    pjn = buscar_pjn(apellido)
    eje = buscar_eje(apellido)
    csjn = buscar_csjn(apellido)
    return {
        "apellido": apellido,
        "resultados": {
            "PJN": pjn,
            "EJE_CABA": eje,
            "CSJN": csjn
        },
        "total": len(pjn) + len(eje) + len(csjn)
    }
