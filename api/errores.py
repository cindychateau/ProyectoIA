import logging

from fastapi.exceptions import RequestValidationError #422: Error de validacion, falla de un dato
from starlette.exceptions import HTTPException as StarletteHTTPException #404: Not found, no encontré algo. 405: Método incorrecto

from fastapi.responses import JSONResponse #construir manualmente la respuesta de HTTP con su código y JSON

logger = logging.getLogger("servicio") #Guarda en consola del servidor lo que pasa internamente

from contratos import ContratoIncumplido

#Diccionario de códigos con etiquetas legibles
CODIGOS = {
    404: "no_encontrado",
    405: "metodo_no_permitido"
}

#MOLDE UNICO: Todas las funciones que tengan error sigan la siguiente estructura de JSON
def error(estado: int, codigo: str, mensaje: str, **extra): #**extra: validación incluyen los campos en los que te equivocaste
    contenido = {"codigo": codigo, "mensaje": mensaje, **extra}
    return JSONResponse(status_code=estado, content=contenido)

#Manejador/Handler 1: 404 y 405
async def error_http(request, exc: StarletteHTTPException):
    #exc = status_code, detail
    codigo = CODIGOS.get(exc.status_code, f"http_{exc.status_code}")
    return error(exc.status_code, codigo, str(exc.detail))

#Manejador 2: 422
async def entrada_invalida(request, exc: RequestValidationError):
    campos = []
    for e in exc.errors():
        # e["loc"] trae algo como ('body', 'pregunta') o ('path', 'pedido_id').
        # [1:] quita 'body'/'path', e isinstance(p, str) ignora números si el JSON venía roto.
        partes = [p for p in e["loc"][1:] if isinstance(p, str)]
        campos.append(
            {
                "campo": ".".join(partes) or "cuerpo",
                "problema": e["msg"],
                # NOTA DE PRIVACIDAD: No incluimos e["input"] para no devolver ni loguear datos sensibles
            }
        )
        #campos = [ {"campo": "pedido_id", "problema": "String should match pattern '^PED-\\d{4}$'"} ]
    return error(
        422,
        "entrada_invalida",
        "La peticion no cumple el formato esperado.",
        campos=campos,
    )

#Manejador 3: 500 Internal Server Error (algo del servidor no funcionó correctamente)
async def error_interno(request, exc: Exception):
    #Quiero detectar si es un error de contrato incumplido
    if isinstance(exc, ContratoIncumplido):
        detalle = str(exc)
    else:
        detalle = type(exc).__name__

    # Registramos el fallo real EN EL SERVIDOR para que los programadores lo investiguen
    logger.error(
        "error interno en %s %s: %s",
        request.method,
        request.url.path,
        detalle,
    )
    # SEGURIDAD: Al cliente le damos un mensaje genérico para no filtrar rutas, SQL ni contraseñas
    return error(500, "error_interno", "Ocurrio un error inesperado.")

def registrar(app):
    app.add_exception_handler(StarletteHTTPException, error_http)
    app.add_exception_handler(RequestValidationError, entrada_invalida)
    app.add_exception_handler(Exception, error_interno)