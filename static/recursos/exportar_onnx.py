"""Entrena un árbol de regresión de la demanda y lo exporta a ONNX.

El fichero demanda.onnx se puede usar después desde Python, JavaScript (Node.js
o navegador) y Java con ONNX Runtime. Necesita: uv add scikit-learn skl2onnx onnxruntime
Uso: python3 exportar_onnx.py
"""
import numpy as np
import onnxruntime as ort
from skl2onnx import to_onnx
from sklearn.metrics import mean_absolute_error
from sklearn.tree import DecisionTreeRegressor

from demanda import demanda, dividir

COLUMNAS = ["hora", "dia", "temp", "lag1", "lag24", "lag168"]

d = demanda()
entreno, valid, _ = dividir(d)
X = entreno[COLUMNAS].to_numpy(np.float32)
modelo = DecisionTreeRegressor(max_depth=6, random_state=0).fit(X, entreno.viajes)
Xv = valid[COLUMNAS].to_numpy(np.float32)
print("error en validación:", round(mean_absolute_error(valid.viajes, modelo.predict(Xv)), 2))

onx = to_onnx(modelo, X[:1])                      # la entrada se llama "X": float32 de 6 columnas
with open("demanda.onnx", "wb") as f:
    f.write(onx.SerializeToString())

sesion = ort.InferenceSession("demanda.onnx")
fila = np.array([[8, 1, 15.0, 12, 20, 22]], np.float32)
print("ONNX Runtime en Python:", sesion.run(None, {"X": fila})[0].ravel().round(1))
