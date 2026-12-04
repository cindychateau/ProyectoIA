import sys
from cadena import SimpleRetriever, SimplePromptTemplate, FakeChatModel, format_docs, parse_output

def forma(valor):
    if isinstance(valor, list):
        claves = sorted({k for e in valor if isinstance(e, dict) for k in e})
        return f"lista de {len(valor)} Document(s), claves {claves}"
    if isinstance(valor, dict):
        return f"AIMessage/dict, claves {list(valor.keys())}"
    return f"{type(valor).__name__}: {str(valor)[:45]!r}"

def paso(nombre, funcion, *args, **kwargs):
    try:
        resultado = funcion(*args, **kwargs)
    except Exception as error:
        print(f"FALLA {nombre} -> {type(error).__name__}: {error}")
        raise SystemExit(1)
    print(f"ok {nombre} -> {forma(resultado)}")
    return resultado

def main(pregunta):
    retriever = SimpleRetriever()
    prompt_tpl = SimplePromptTemplate()
    llm = FakeChatModel()

    docs = paso("retriever.invoke", retriever.invoke, pregunta)
    context = format_docs(docs)
    prompt = paso("prompt.format", prompt_tpl.format, context=context, question=pregunta)
    ai_msg = paso("llm.invoke", llm.invoke, prompt)
    paso("parse_output", parse_output, ai_msg, docs)

if __name__ == "__main__":
    main(" ".join(sys.argv[1:]) or "¿Cuál es el plazo para devolver?")