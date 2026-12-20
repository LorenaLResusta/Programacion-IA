"""Exporta el modelo de demanda de Keras a SavedModel, TensorFlow Lite y ONNX, y comprueba
que los tres dan la misma predicción."""
import os, subprocess, sys
os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "3")
import keras, numpy as np, tensorflow as tf
m = keras.models.load_model("demanda.keras")
x = np.array([[8, 0, 15, 0, 12, 20]], "float32")       # 8 h, laborable, 15 °C, sin lluvia, lag1 12, lag24 20
print("keras", m.predict(x, verbose=0).ravel())
m.export("demanda_savedmodel")                                # SavedModel para TF Serving
conv = tf.lite.TFLiteConverter.from_keras_model(m)
open("demanda.tflite", "wb").write(conv.convert())
it = tf.lite.Interpreter("demanda.tflite"); it.allocate_tensors()
it.set_tensor(it.get_input_details()[0]["index"], x); it.invoke()
print("tflite", it.get_tensor(it.get_output_details()[0]["index"]).ravel())
import onnxruntime as ort
# ONNX a partir del SavedModel (más fiable que exportar directamente desde Keras)
subprocess.run([sys.executable, "-m", "tf2onnx.convert", "--saved-model", "demanda_savedmodel",
                "--output", "demanda_keras.onnx", "--opset", "17"], check=True, capture_output=True)
s = ort.InferenceSession("demanda_keras.onnx")
nombre = s.get_inputs()[0].name; print("entrada", nombre, s.get_inputs()[0].shape)
print("onnx", s.run(None, {nombre: x})[0].ravel())
for f in ["demanda.keras", "demanda.tflite", "demanda_keras.onnx"]: print(f, os.path.getsize(f))
