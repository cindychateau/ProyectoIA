from contratos import AIMessage, Document, exigir

#CORPUS
MANUAL = [
    {
        "source": "manual.pdf",
        "palabras": ("devol", "reembol"),
        "page_content": "Tienes 30 días para la devolución"
    },
    {
        "source": "manual.pdf",
        "palabras": ("envio", "entrega"),
        "page_content": "Los envíos tardan 5 días hábiles."
    }
]

SIN_INFORMACION = "No encuentro esa información en el manual"

#Retriever: Recuperar los docs del corpus
class SimpleRetriever:
    #LangChain todos los retrievers usan invoke para extraer la info de Chroma
    def invoke(self, query: str) -> list[dict]:
        consulta = query.lower()
        resultados = []
        for entrada in MANUAL:
            if any(palabras in consulta for palabras in entrada["palabras"]):
                resultados.append(
                    {
                        "page_content": entrada["page_content"],
                        "metadata": {"source": entrada["source"]}
                    }
                )
        
        return resultados

#PromptTemplate: Arma la instrucción paso al LLM
class SimplePromptTemplate:
    def format(self, context: str, question: str) -> str:
        return (
            "Responde solo con el contexto. Si no alcanza, dilo \n"
            f"Contexto: \n{context}\n"
            f"Pregunta: {question}"
        )

#Simula el modelo
class FakeChatModel:
    #Utiliza el método invoca para recibir el prompt
    def invoke(self, prompt: str) -> dict:
        #Divide el contexto y la pregunta
        _, _, resto = prompt.partition("Contexto:\n")
        contexto, _, _ = resto.partition("\nPregunta:")
        lineas = [
            ln[2:] for ln in contexto.splitlines() if ln[:2] == "- "
        ]

        respuesta = lineas[0] if lineas else SIN_INFORMACION

        return {"content": respuesta}

#Une los textos de los documentos en viñetas y saltos de línea
def format_docs(docs: list[dict]) -> str:
    return "\n".join(f"- {doc['page_content']}" for doc in docs)

#Extraer el texto final y recolectar las fuentes
def parse_output(ai_message: dict, docs: list[dict]) -> tuple[str, list[str]]:
    sources = []
    for doc in docs:
        fuente = doc["metadata"]["source"]
        if fuente not in sources:
            sources.append(fuente)

    return ai_message["content"], sources

class RAGChain:
    def __init__(self, retriever=None, prompt_template=None, llm=None):
        self.retriever = retriever or SimpleRetriever()
        self.prompt_template = prompt_template or SimplePromptTemplate()
        self.llm = llm or FakeChatModel()
    
    def invoke(self, question: str) -> tuple[str, list[str]]:
        #1. Retrieve: Buscar los documentos relevantes
        docs = self.retriever.invoke(question)
        exigir(list[Document], docs, "retriever.invoke") #Valida la salida del recuperador vs molde Document

        #2. Armado de prompt: Formatear docs e insertar en prompt
        context = format_docs(docs)
        prompt = self.prompt_template.format(context=context, question=question)

        #3. Generamos la respuesta: Enviando el prompt al modelo de lenguaje
        ai_message = self.llm.invoke(prompt)
        exigir(AIMessage, ai_message, "llm.invoke")

        #4. Parsear: extraer la respuesta final y las fuentes
        return parse_output(ai_message, docs)

chain = RAGChain()