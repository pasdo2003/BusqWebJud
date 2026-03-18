
# Bot Judicial - Backend Cloud (FastAPI)

Este backend realiza búsquedas en PJN, EJE CABA y CSJN.

## Deploy en Render
1. Subir repo a GitHub
2. Crear "Nuevo servicio web" en Render
3. Build command:
```
pip install -r requirements.txt
```
4. Start command:
```
uvicorn main:app --host 0.0.0.0 --port $PORT
```
