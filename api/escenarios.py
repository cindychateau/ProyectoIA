# ==============================================================================
# ARCHIVO: escenarios.py
# PROPÓSITO: Definir los casos de prueba de extremo a extremo (End-to-End).
#            Cada diccionario representa una pregunta real de usuario, el código
#            HTTP esperado, fragmentos obligatorios/prohibidos y las fuentes.
# ==============================================================================

LARGA = "a" * 600  # Excede el límite de max_length=500 definido en esquemas.py

ESCENARIOS = [
    # --- CATEGORÍA: FRECUENTE (Casos de uso principales) ---
    {
        "id": "E-01",
        "categoria": "frecuente",
        "descripcion": "plazo de devolucion",
        "pregunta": "Cual es el plazo para devolver un producto?",
        "estado": 200,
        "contiene": ["30 días"],
        "fuentes": ["manual.pdf"],
    },
    {
        "id": "E-02",
        "categoria": "frecuente",
        "descripcion": "tiempo de envio",
        "pregunta": "Cuanto tarda el envio?",
        "estado": 200,
        "contiene": ["5 días hábiles"],
        "fuentes": ["manual.pdf"],
    },

    # --- CATEGORÍA: VARIANTE (Mayúsculas, tildes, espacios) ---
    {
        "id": "E-03",
        "categoria": "variante",
        "descripcion": "todo en mayusculas",
        "pregunta": "DEVOLVER UN PRODUCTO",
        "estado": 200,
        "contiene": ["30 días"],
        "fuentes": ["manual.pdf"],
    },
    {
        "id": "E-04",
        "categoria": "variante",
        "descripcion": "envio con tilde",
        "pregunta": "¿Cuánto tarda el envío?",
        "estado": 200,
        "contiene": ["5 días hábiles"],
        "fuentes": ["manual.pdf"],
    },
    {
        "id": "E-05",
        "categoria": "variante",
        "descripcion": "envios en plural, con tilde",
        "pregunta": "¿Hacen envíos a regiones?",
        "estado": 200,
        "contiene": ["5 días hábiles"],
        "fuentes": ["manual.pdf"],
    },
    {
        "id": "E-06",
        "categoria": "variante",
        "descripcion": "espacios de sobra",
        "pregunta": " reembolso ",
        "estado": 200,
        "contiene": ["30 días"],
        "fuentes": ["manual.pdf"],
    },

    # --- CATEGORÍA: COMPUESTA (Dos temas en una sola pregunta) ---
    {
        "id": "E-07",
        "categoria": "compuesta",
        "descripcion": "una pregunta sobre dos temas",
        "pregunta": "Cuanto tarda el envio y puedo devolver?",
        "estado": 200,
        "contiene": ["30 días", "5 días hábiles"],
        "fuentes": ["manual.pdf"],
    },

    # --- CATEGORÍA: FUERA DE ALCANCE (No debe alucinar) ---
    {
        "id": "E-08",
        "categoria": "fuera de alcance",
        "descripcion": "tema que el manual no cubre",
        "pregunta": "Venden gift cards?",
        "estado": 200,
        "contiene": ["No encuentro esa información"],
        "fuentes": [],
    },
    {
        "id": "E-09",
        "categoria": "fuera de alcance",
        "descripcion": "estado de un pedido por el chat",
        "pregunta": "Donde esta mi pedido PED-1001?",
        "estado": 200,
        "contiene": ["No encuentro esa información"],
        "fuentes": [],
    },

    # --- CATEGORÍA: SIN MEZCLA (No debe contaminar con otros temas) ---
    {
        "id": "E-10",
        "categoria": "sin mezcla",
        "descripcion": "devolver un pedido, sin hablar de envios",
        "pregunta": "Puedo devolver un pedido?",
        "estado": 200,
        "contiene": ["30 días"],
        "no_contiene": ["5 días"],
        "fuentes": ["manual.pdf"],
    },

    # --- CATEGORÍA: ERROR ESPERADO (Validaciones Pydantic) ---
    {
        "id": "E-11",
        "categoria": "error esperado",
        "descripcion": "pregunta vacia",
        "pregunta": "",
        "estado": 422,  # Error intencional en el escenario (la API devuelve 422)
        "contiene": ["entrada_invalida"],
    },
    {
        "id": "E-12",
        "categoria": "error esperado",
        "descripcion": "pregunta de 600 caracteres",
        "pregunta": LARGA,
        "estado": 422,
        "contiene": ["at most 500 characters"],
    },
]