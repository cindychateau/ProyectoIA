#pip install fastapi uvicorn pydantic httpx2
#FastAPI: framework que me permite crear una API con endpoints (método, ruta, cuerpo)
#Uvicorn: implementar mi servidor web de manera local
#Para ejecutar mi API: uvicorn main:app --reload, Otro puerto: uvicorn main:app --reload --port 8001

from fastapi import FastAPI, status, HTTPException, Path #importamos FastAPI

#Pydantic: Establecer clases y validar información (importar esquemas)
from esquemas import Consulta, Respuesta, EstadoEnvio

#Annotated es una forma de pegar metadatos y reglas de validación para un parámetro
from typing import Annotated

from errores import registrar

app = FastAPI(title="API de ejemplos en clase", version="0.1.0") #Construye mi aplicación

registrar(app) #Activar mis manejadores personalizados

#@app.metodo("/ruta")
#def funcion(): #Accion y respuesta que quiero entregar al usuario
@app.get("/bienvenido") #PATH
def bienvenido():
    return {"respuesta": "¡Bienvenido a FastAPI!"}

#Parámetro de Consulta / Query Parameter
#http://127.0.0.1:8000/search?q=perritos
@app.get("/search", tags=["busquedas"], summary="Búsqueda de término q")
def search(q: str): #q = "perritos"
    """
    Recibe un término de búsqueda, y muestra las fuentes encontradas.
    """
    #Parámetro de consulta para por ejemplo buscar algo en tu RAG
    return {"respuesta": f"Estás buscando: {q}"} #Estás buscando: perritos

#Parámetro de Ruta / Path Parameter
#http://127.0.0.1:8000/busqueda/computadora
@app.get("/busqueda/{termino}", tags=["busquedas"])
def busqueda(termino: str): #termino = "computadora"
    return {"respuesta": f"Estás buscando: {termino} a través de la ruta"}

@app.post("/consultas_v1", status_code=201) #status_code=status.HTTP_201_CREATED
def consultar_v1(datos: dict): #datos = {'pregunta': '¿Cuánto tengo para hacer mi devolucion?', 'status': 'False'}
    print(datos)
    pregunta = datos["pregunta"]
    #Consulta a tu RAG
    if "devolucion" in pregunta.lower():
        return {
            "respuesta": "Tienes 30 días para hacer la devolución",
            "fuentes": ["manual.pdf"]
        }
    
    return {
        "respuesta": "No encuentro esa información en el manual",
        "fuentes": []
    }

@app.post(
        "/consultas_v2", 
        summary="Consulta de manual", 
        tags=["consultas"],
        response_model=Respuesta)
def consultar_v2(datos: Consulta):
    if "devolucion" in datos.pregunta.lower():
        return Respuesta(
            respuesta="Tienes 30 días para la devolución.",
            fuentes=["manual.pdf"]
        )
    return Respuesta(
        respuesta="No encuentro esa información en el manual",
        fuentes=["manual.pdf"]
    )

#Base de datos simulada para buscar pedidos
PEDIDOS = {
    "PED-1001": "En tránsito",
    "PED-1002": "Entregado"
}

@app.get(
    "/envios/{pedido_id}",
    response_model=EstadoEnvio,
    summary="Consulta de envíos",
    tags=["envios"]
)
def consultar_envio(
    #Valido que la ruta (PATH) cumpla con el patrón establecido
    pedido_id: Annotated[
        str,
        Path(
            pattern=r"^PED-\d{4}$",
            description="Identificador con formato PED-0000",
            examples=["PED-1001"]
        )
    ]
    ):
    """
    Devuelve el estado del pedido según los datos simulados.
    """
    estado = PEDIDOS.get(pedido_id)
    if estado is None:
        raise HTTPException(status_code=404, detail=f"No se encontró el pedido {pedido_id}")
    
    return EstadoEnvio(pedido_id=pedido_id, estado=estado)