from pydantic import BaseModel, Field, ConfigDict

class Consulta(BaseModel):
    #pregunta: str

    #Limpieza automática (quitar espacios al inicio y fin)
    model_config = ConfigDict(str_strip_whitespace=True)

    pregunta: str = Field(
        #Documentación
        description="Pregunta del usuario, en lenguaje natural",
        examples=["¿Cuál es el plazo para devolucion?"],
        #VALIDACIONES
        min_length=3, #Min caracteres: 3
        max_length=500 #No quiero una pregunta gigante. (Ahorrar costos al llamar LLM/RAG)
    )

    """
    edad: int = Field(
        gt = 5, #Mayor a 5. GT = Greater than. GE = Greater or equal
        lt = 65, #Menor a 65. LT = Less than. LE = Less or equal
        multiple_of = 5 #Que el valor numérico sea multiple de 5
    )

    rut: str = Field(
        pattern = 'EXPRESION REGULAR'
    )
    """

class Respuesta(BaseModel):
    respuesta: str
    fuentes: list[str]

class EstadoEnvio(BaseModel):
    pedido_id: str
    estado: str