
import requests
from bs4 import BeautifulSoup

def buscar_csjn(apellido):
    url = "https://www.csjn.gov.ar/causas-en-tramite"
    try:
        r = requests.get(url, timeout=10)
        soup = BeautifulSoup(r.text, "html.parser")
        titulos = soup.find_all("a")
        coincidencias = [t.get_text(strip=True) for t in titulos if apellido.lower() in t.get_text(strip=True).lower()]
        return coincidencias[:5] or [f"Sin resultados CSJN para {apellido}"]
    except:
        return ["Error consultando CSJN"]
