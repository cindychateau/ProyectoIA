import json
import os
import urllib.error
import urllib.request
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse

#127.0.0.1:8000
#Busca en las variables de entorno (venv, o en las que le pasemos a través de la Dockerfile/compose)
API_URL = os.environ.get("API_URL", "http://api:8000") #api el nombre del contenedor de mi backend
app = FastAPI(title="Interfaz de Consultas")

PAGINA = """<!doctype html>
<meta charset="utf-8">
<title>Asistente de soporte</title>
<h1>Asistente de soporte</h1>
<input id="q" size="40" placeholder="Escribe tu pregunta (ej. Devolucion?)">
<button onclick="preguntar()">Preguntar</button>
<pre id="r"></pre>
<script>
async function preguntar() {
  const q = encodeURIComponent(document.getElementById("q").value);
  const r = await fetch("/preguntar?texto=" + q);
  document.getElementById("r").textContent = JSON.stringify(await r.json(), null, 2);
}
</script>"""

@app.get("/", response_class=HTMLResponse)
def inicio():
    return PAGINA

#Endpoint para revisar que la conexión sea la correcta
@app.get("/salud")
def salud():
    return {"estado": "ok", "api": API_URL}

@app.get("/preguntar")
def preguntar(texto: str): #texto del input
    datos = json.dumps({"pregunta": texto}).encode()
    peticion = urllib.request.Request(
        API_URL + "/consultas_v2",
        data=datos,
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(peticion, timeout=5) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        return JSONResponse(json.loads(e.read()), status_code=e.code)
    except OSError:
        return JSONResponse(
            {"codigo": "api_no_disponible", "mensaje": "No se pudo contactar a la API."},
            status_code=502,
        )