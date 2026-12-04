FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

#COPY . .

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY main.py esquemas.py errores.py cadena.py contratos.py ./

RUN useradd --create-home --uid 10001 app
USER app

EXPOSE 8000

HEALTHCHECK --interval=5s --timeout=3s --retries=3 \
  CMD python -c "import urllib.request as u; u.urlopen('http://127.0.0.1:8000/bienvenido')"

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]