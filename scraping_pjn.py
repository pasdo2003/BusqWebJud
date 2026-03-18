
import requests
from bs4 import BeautifulSoup

def buscar_pjn(apellido):
    url = "https://www.pjn.gov.ar/consultas"
    try:
        r = requests.get(url, timeout=10)
        soup = BeautifulSoup(r.text, "html.parser")
        resultados = soup.find_all("a")
        coincidencias = [t.get_text(strip=True) for t in resultados if apellido.lower() in t.get_text(strip=True).lower()]
        return coincidencias[:5] or ["Sin resultados en PJN"]
    except:
        return ["Error consultando PJN"]
