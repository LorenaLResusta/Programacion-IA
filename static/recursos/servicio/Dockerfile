# Imagen del servicio de previsión de BiciTuria
FROM python:3.12-slim

# Sin ficheros .pyc y con la salida sin búfer (los registros se ven al momento)
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1

WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ app/
COPY web/ web/

# Usuario sin privilegios: si alguien compromete el servicio, no es root
RUN useradd --create-home prevision && mkdir registros && chown prevision registros
USER prevision

EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/salud')"
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
