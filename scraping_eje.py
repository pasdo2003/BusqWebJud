
import requests
from bs4 import BeautifulSoup

def buscar_eje(apellido):
    url = "https://eje.juscaba.gob.ar/iol-ui"
    try:
        r = requests.get(url, timeout=10)
        return [f"EJE CABA — (MVP) Resultado para {apellido}"]
    except:
        return ["Error consultando EJE CABA"]
