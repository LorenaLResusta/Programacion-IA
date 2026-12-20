# Servicio de previsión de BiciTuria

1. Copia en `app/` el `demanda.onnx` que generaste en la unidad 1 con `exportar_onnx.py`.
2. Instala las dependencias: `uv add -r requirements.txt -r requirements-dev.txt` (o `pip install -r …` en un entorno virtual).
3. Pruebas: `uv run pytest -q`
4. En local: `uv run uvicorn app.main:app --reload` y abre http://localhost:8000 (página) y http://localhost:8000/docs (API).
5. En un contenedor: crea un `.dockerignore` con `registros/`, `tests/`, `__pycache__/` y `.env`, y ejecuta `docker compose up -d --build`.
6. Uso simulado y evaluación (necesitan `demanda.py` y la carpeta `datos/`):
   `python3 simular_uso.py 2026-11-01 2026-12-31` y `python3 evaluar_uso.py registros/predicciones.jsonl`
