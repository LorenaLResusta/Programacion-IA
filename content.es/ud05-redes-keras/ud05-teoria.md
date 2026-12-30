---
title: "UD05 · Teoría"
weight: 1
bookToc: true
---

# UD05 · Modelado de redes neuronales con TensorFlow y Keras

## Resumen del tema

En Sistemas de aprendizaje automático construiste redes neuronales pequeñas para entender cómo aprenden. Ahora toca **programarlas como se hace en la industria**: con **TensorFlow y Keras**, una de las bibliotecas de redes neuronales más usadas. Keras ofrece **capas predefinidas** que se apilan como piezas, se encarga del entrenamiento y permite guardar el modelo y llevarlo a un servidor, a un móvil o al navegador. En esta unidad defines modelos secuenciales y funcionales, los compilas y los entrenas, controlas el entrenamiento con **retrollamadas**, reutilizas **modelos preentrenados** y **exportas** el resultado a varios formatos.

{{< ra "RA2:b,c,d,e" >}}

> [!TIP]
> **Desde cero.** Keras es como un juego de construcción: hay piezas ya fabricadas (capas densas, convolucionales, de normalización) y tú decides cuáles usar y en qué orden. No tienes que fabricar las piezas, pero sí saber para qué sirve cada una y cómo encajan.

### Objetivos de aprendizaje

- Describir TensorFlow y Keras y su papel en el desarrollo de redes neuronales.
- Definir modelos con la API secuencial y la funcional usando capas predefinidas.
- Compilar y entrenar un modelo, y evaluar sus resultados.
- Controlar el entrenamiento con retrollamadas y TensorBoard.
- Reutilizar modelos preentrenados y exportar modelos a varios formatos.

---

## 1. TensorFlow y Keras

**{{< g "tensorflow" "TensorFlow" >}}** es una biblioteca de cálculo numérico de Google, publicada en 2015, que trabaja con **tensores** (matrices de cualquier número de dimensiones), calcula **gradientes** automáticamente y ejecuta los cálculos en CPU, GPU o TPU. **{{< g "keras" "Keras" >}}** es la interfaz de alto nivel para definir y entrenar redes. Desde **Keras 3** puede funcionar sobre TensorFlow, PyTorch o JAX: el mismo código sirve con los tres motores.

| Pieza | Para qué |
|---|---|
| `keras.layers` | Capas predefinidas: densas, convolucionales, recurrentes, de normalización… |
| `keras.Sequential`, `keras.Model` | Definir el modelo |
| `compile`, `fit`, `evaluate`, `predict` | Entrenar, evaluar y usar el modelo |
| `keras.callbacks` | Actuar durante el entrenamiento |
| `keras.applications` | Modelos preentrenados con ImageNet |
| `keras.datasets` | Conjuntos de datos de ejemplo (MNIST, CIFAR…) |
| TensorBoard | Visualizar el entrenamiento |
| TensorFlow Lite (LiteRT), TensorFlow.js, TF Serving | Ejecutar el modelo en móviles, en el navegador o en un servidor |

Su gran alternativa es **PyTorch**, preferido en investigación; en la práctica, las dos sirven para casi todo y las ideas son las mismas. Se instala con `uv add tensorflow tensorboard` (o `pip install` dentro de un entorno virtual).

{{< practicas "5.1" >}}

## 2. El modelo secuencial

Un modelo **secuencial** es una pila de capas en la que cada una recibe la salida de la anterior. Esta red reconoce los dígitos escritos a mano del conjunto MNIST (60 000 imágenes de 28 × 28 píxeles para entrenar y 10 000 para evaluar):

```python
import keras

(xtr, ytr), (xte, yte) = keras.datasets.mnist.load_data()
xtr, xte = xtr / 255.0, xte / 255.0                # píxeles entre 0 y 1

modelo = keras.Sequential([
    keras.Input(shape=(28, 28)),
    keras.layers.Flatten(),                         # 28 × 28 → 784 números
    keras.layers.Dense(128, activation="relu"),
    keras.layers.Dense(10, activation="softmax"),   # una probabilidad por dígito
])
modelo.summary()
```

`summary()` muestra cada **{{< g "capa" "capa" >}}**, la forma de su salida y su número de parámetros: la capa densa de 128 neuronas tiene 784 × 128 pesos + 128 sesgos = 100 480 parámetros, y el modelo entero, 101 770. La primera dimensión de las formas aparece como `None`: es el tamaño del **lote**, que puede variar.

{{< ilustra id="ud05-secuencial" alt="Red secuencial: seis datos de entrada, una capa de 4 neuronas, otra de 3 y una salida. Todas las neuronas de una capa se unen con todas las de la siguiente." pie="Capas una detrás de otra: Dense es «todas con todas»." >}}

{{< practicas "5.2" >}}

## 3. Compilar, entrenar y evaluar

Antes de entrenar se **compila** el modelo, eligiendo tres cosas:

| Elemento | Qué es | Elección habitual |
|---|---|---|
| **Optimizador** | Cómo se ajustan los pesos con los gradientes | `adam` casi siempre; `SGD` con tasa de aprendizaje para casos concretos |
| **Pérdida** | Qué error se minimiza | `mse` o `mae` en regresión; `binary_crossentropy` en clasificación binaria; `sparse_categorical_crossentropy` si las clases son enteros |
| **Métricas** | Qué se muestra para entender el resultado | `accuracy`, `mae`, `AUC` |

```python
modelo.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
historia = modelo.fit(xtr, ytr, epochs=5, batch_size=32, validation_split=0.1)
print(modelo.evaluate(xte, yte))        # [pérdida, exactitud]
```

`fit` recorre los datos de entrenamiento varias veces (**épocas**), en **lotes** de 32 ejemplos, y reserva un 10 % para **validar** al final de cada época. Devuelve la historia de pérdidas y métricas, que conviene dibujar. Esta red alcanza un **97,4 %** de exactitud en los 10 000 dígitos de evaluación tras cinco épocas.

Los datos importan tanto como la red: con los píxeles **sin normalizar** (de 0 a 255) y descenso de gradiente con tasa 0,1, la misma red se queda en un 11 % de exactitud, lo mismo que contestar al azar. Los gradientes se disparan y la red no aprende.

{{< ilustra id="ud05-epocas" alt="Error según las épocas. El de entrenamiento baja siempre. El de validación baja y a partir de un punto vuelve a subir: ahí empieza el sobreajuste y ahí conviene parar." pie="Donde la línea naranja empieza a subir, la red ya está memorizando." >}}

> [!TIP]
> **Mira las dos curvas.** Si la de entrenamiento baja y la de validación sube, la red está memorizando. Para ahí.

{{< practicas "5.3" >}}

## 4. Capas predefinidas

| Capa | Qué hace | Cuándo |
|---|---|---|
| `Dense` | Cada neurona conectada con todas las entradas | Datos tabulares, parte final de cualquier red |
| `Conv2D` | Filtros que recorren la imagen y detectan patrones locales | Imágenes |
| `MaxPooling2D` | Reduce la imagen quedándose con el máximo de cada zona | Tras las convoluciones |
| `Flatten` | Convierte una matriz en un vector | Entre convoluciones y capas densas |
| `Dropout` | Apaga al azar una fracción de neuronas al entrenar | Contra el sobreajuste |
| `BatchNormalization` | Normaliza las activaciones de cada lote | Redes profundas, entrenamiento más estable |
| `Normalization` | Estandariza las entradas con la media y la desviación aprendidas | Datos tabulares |
| `Embedding` | Convierte un entero (una categoría, una palabra) en un vector aprendido | Variables categóricas, texto |
| `LSTM`, `GRU` | Procesan secuencias recordando lo anterior | Series temporales, texto |
| `RandomFlip`, `RandomRotation` | Aumentan los datos con variaciones al entrenar | Imágenes |

Una **red convolucional** sencilla para MNIST:

```python
cnn = keras.Sequential([
    keras.Input(shape=(28, 28, 1)),
    keras.layers.Conv2D(16, 3, activation="relu"),
    keras.layers.MaxPooling2D(),
    keras.layers.Conv2D(32, 3, activation="relu"),
    keras.layers.MaxPooling2D(),
    keras.layers.Flatten(),
    keras.layers.Dropout(0.3),
    keras.layers.Dense(10, activation="softmax"),
])
```

Con solo **12 810 parámetros** (ocho veces menos que la red densa) llega al **98,5 %**: las convoluciones aprovechan que en una imagen importan los patrones locales, estén donde estén.

{{< practicas "5.4" >}}

## 5. El modelo funcional y la red de la demanda

La API secuencial no sirve cuando el modelo tiene **varias entradas**, varias salidas o ramas. Para eso está la API **funcional**: cada capa se llama como una función sobre la salida de otra, y al final se indica qué son las entradas y las salidas.

Para la demanda de BiciTuria, una red secuencial que recibe la hora como un número (0 a 23) tiene que aprender que las 8 y las 18 son horas punta y las 3 no, a partir de un solo número. Es más fácil darle la hora como **categoría** con una capa `Embedding`, que aprende un vector de 4 números para cada hora:

```python
NUM = ["finde", "temp", "lluvia_mm", "lag1", "lag24"]

e_hora = keras.Input(shape=(), dtype="int32", name="hora")
e_num = keras.Input(shape=(len(NUM),), name="num")
norm = keras.layers.Normalization()
norm.adapt(tr[NUM].to_numpy("float32"))           # aprende medias y desviaciones

h = keras.layers.Embedding(24, 4)(e_hora)
x = keras.layers.Concatenate()([h, norm(e_num)])
x = keras.layers.Dense(64, activation="relu")(x)
x = keras.layers.Dense(32, activation="relu")(x)
salida = keras.layers.Dense(1)(x)

modelo = keras.Model([e_hora, e_num], salida)
modelo.compile(optimizer=keras.optimizers.Adam(1e-3), loss="mae")
```

Con los datos partidos como siempre (entrenamiento hasta septiembre, validación en octubre y evaluación en noviembre y diciembre):

| Modelo | Épocas | MAE en evaluación |
|---|---|---|
| Referencia: media por hora y tipo de día | — | 2,97 |
| Red secuencial, hora como número | 200 | 3,17 |
| Red funcional, hora con `Embedding` | 56 | **2,78** |

La misma cantidad de datos y casi los mismos parámetros (unos 2600 y 2900): la diferencia está en **cómo se representan** las entradas.

{{< animacion titulo="Dos entradas, una predicción" alto="270" >}}
nodos:
  - {id: eh, x: 95, y: 70, t: "hora (0-23)", forma: etiqueta, w: 120, h: 36, c: 1}
  - {id: en, x: 105, y: 180, t: "finde, tiempo, retardos", forma: etiqueta, w: 190, h: 36, c: 1}
  - {id: em, x: 275, y: 70, t: "Embedding", forma: caja, w: 110, h: 44, c: 2}
  - {id: no, x: 275, y: 180, t: "Normalization", forma: caja, w: 120, h: 44, c: 2}
  - {id: co, x: 405, y: 125, t: "Concatenate", forma: caja, w: 110, h: 44, c: 3}
  - {id: de, x: 515, y: 125, t: "Dense ×2", forma: caja, w: 90, h: 44, c: 3}
  - {id: sa, x: 600, y: 125, t: "viajes", forma: circulo, r: 30, c: 2}
  - {id: m, x: 350, y: 250, t: "", forma: texto, w: 620, h: 20}
flechas:
  - {id: f1, de: eh, a: em}
  - {id: f2, de: en, a: no}
  - {id: f3, de: em, a: co}
  - {id: f4, de: no, a: co}
  - {id: f5, de: co, a: de}
  - {id: f6, de: de, a: sa}
pasos:
  - texto: "El modelo funcional tiene **dos entradas**: la hora, como un entero, y las variables numéricas."
    mostrar: [eh, en, m]
    cambiar: {m: "Dos entradas"}
  - texto: "La hora pasa por un **Embedding**, que aprende un vector para cada hora; los números se **normalizan**."
    mostrar: [em, no, f1, f2]
    resaltar: [em, no]
    cambiar: {m: "Cada entrada con su capa"}
  - texto: "**Concatenate** une los dos caminos en un solo vector."
    mostrar: [co, f3, f4]
    resaltar: [co]
    cambiar: {m: "Unir"}
  - texto: "Las capas densas combinan todo y la última neurona da los **viajes** previstos."
    mostrar: [de, sa, f5, f6]
    resaltar: [sa]
    cambiar: {m: "MAE 2,78 frente a 3,17 de la red secuencial"}
{{< /animacion >}}

{{< practicas "5.5" >}}

## 6. Retrollamadas y TensorBoard

Una **{{< g "callback" "retrollamada" >}}** (*callback*) es una función que Keras ejecuta en momentos del entrenamiento, normalmente al final de cada época:

| Retrollamada | Qué hace |
|---|---|
| `EarlyStopping` | Para cuando la métrica de validación deja de mejorar durante `patience` épocas y, con `restore_best_weights=True`, recupera los mejores pesos |
| `ModelCheckpoint` | Guarda el modelo (o solo el mejor) en disco |
| `ReduceLROnPlateau` | Reduce la tasa de aprendizaje cuando la mejora se estanca |
| `TensorBoard` | Escribe registros para visualizarlos |
| `CSVLogger` | Guarda la historia en un CSV |

```python
retro = [
    keras.callbacks.EarlyStopping(patience=15, restore_best_weights=True),
    keras.callbacks.ModelCheckpoint("mejor.keras", save_best_only=True),
    keras.callbacks.TensorBoard("registros/demanda"),
]
modelo.fit(X, y, validation_data=(Xv, yv), epochs=200, callbacks=retro)
```

Con `EarlyStopping`, la red de la demanda paró sola en la época 56 de las 200 previstas. **TensorBoard** (`tensorboard --logdir registros`) muestra en el navegador las curvas de pérdida de entrenamiento y validación de varios experimentos a la vez, el grafo del modelo y la distribución de los pesos. Cuando la curva de validación sube mientras la de entrenamiento baja, hay **sobreajuste**.

{{< practicas "5.6" >}}

## 7. Modelos preentrenados y ajuste fino

Entrenar una red de imágenes desde cero exige millones de imágenes. La **{{< g "transfer" "transferencia de aprendizaje" >}}** reutiliza una red ya entrenada con un conjunto enorme (ImageNet, 1,2 millones de imágenes en 1000 clases): sus primeras capas ya saben detectar bordes, texturas y formas, y solo hay que enseñarle la tarea nueva.

```python
base = keras.applications.MobileNetV2(input_shape=(160, 160, 3), include_top=False,
                                      weights="imagenet", pooling="avg")
base.trainable = False                       # 1. congelar la base

entrada = keras.Input((160, 160, 3))
x = keras.layers.RandomFlip("horizontal")(entrada)
x = keras.applications.mobilenet_v2.preprocess_input(x)
x = base(x, training=False)
x = keras.layers.Dropout(0.2)(x)
salida = keras.layers.Dense(5, activation="softmax")(x)   # 2. cabeza nueva
modelo = keras.Model(entrada, salida)
```

Con un conjunto de 3670 fotos de flores de 5 clases, la base congelada (2,26 millones de parámetros) deja solo **6405 parámetros entrenables**. En tres épocas, menos de un minuto en una CPU, se llega a un **87,9 %** de exactitud en validación. Después, el **ajuste fino** descongela las últimas 20 capas de la base y entrena con una tasa de aprendizaje muy baja (10⁻⁵) para no destruir lo aprendido: dos épocas más suben al **90,3 %**.

Para BiciTuria, la misma técnica serviría para clasificar las fotos que los usuarios adjuntan a las incidencias (rueda pinchada, sillín roto) con unos cientos de fotos etiquetadas. Además de `keras.applications`, hay miles de modelos preentrenados en **Kaggle Models** y **Hugging Face**, cada uno con su licencia.

{{< ilustra id="ud05-ajuste-fino" alt="Ajuste fino. Las primeras capas de la red ya entrenada se congelan, porque reconocen bordes y formas que sirven para todo. Solo se cambia y se entrena la última parte con las fotos propias." pie="Se aprovecha lo aprendido y solo se entrena el final." >}}

{{< practicas "5.7" >}}

## 8. Guardar y exportar modelos

| Formato | Cómo | Para qué |
|---|---|---|
| `.keras` | `modelo.save("demanda.keras")` y `keras.models.load_model` | Guardar y seguir trabajando en Keras |
| SavedModel | `modelo.export("demanda_savedmodel")` | Servir con TensorFlow Serving; base para otras conversiones |
| TensorFlow Lite (LiteRT) | `tf.lite.TFLiteConverter.from_keras_model(modelo)` | Móviles y dispositivos pequeños; admite cuantización |
| {{< g "onnx" "ONNX" >}} | `python -m tf2onnx.convert --saved-model …` | Usarlo desde Java, JavaScript, C#… con ONNX Runtime (unidad 1) |
| TensorFlow.js | `tensorflowjs_converter` | Ejecutarlo en el navegador o en Node.js |

El modelo de demanda ocupa 60 KB en `.keras`, 13 KB en TensorFlow Lite y 13 KB en ONNX, y los tres predicen lo mismo para la misma entrada: **20,07 viajes**. Esa comprobación no es un trámite: al exportar la red con `modelo.export(…, format="onnx")`, la versión usada de Keras convirtió la media y la desviación de la capa `Normalization` en entradas del modelo, y ONNX Runtime pedía datos que no existían. Pasar por el SavedModel lo resolvió. **Después de exportar, compara siempre las predicciones** con las del modelo original.

{{< practicas "5.8" >}}

## Autoevaluación

{{< quiz >}}
- q: "¿Qué pérdida eliges para clasificar dígitos cuando las etiquetas son enteros del 0 al 9?"
  options: ["mse", "binary_crossentropy", "sparse_categorical_crossentropy", "mae"]
  answer: 2
  explain: "Varias clases con etiquetas enteras."
- q: "¿Por qué la red de la demanda con Embedding para la hora mejora a la secuencial?"
  options: ["Porque tiene muchos más parámetros", "Porque trata la hora como categoría y aprende un vector para cada una", "Porque entrena más épocas", "Porque no normaliza"]
  answer: 1
  explain: "Casi los mismos parámetros; cambia la representación."
- q: "¿Qué hace EarlyStopping con restore_best_weights=True?"
  options: ["Para al llegar a la última época", "Para cuando la validación deja de mejorar y recupera los mejores pesos", "Guarda un registro para TensorBoard", "Reduce la tasa de aprendizaje"]
  answer: 1
  explain: "La red de la demanda paró en la época 56."
- q: "En la transferencia de aprendizaje, ¿por qué se congela primero la base?"
  options: ["Para que ocupe menos", "Para entrenar solo la cabeza nueva sin estropear lo que la base ya sabe", "Porque no se puede entrenar", "Para que vaya en el navegador"]
  answer: 1
  explain: "Luego, el ajuste fino con tasa muy baja."
- q: "¿Qué capa ayuda contra el sobreajuste apagando neuronas al azar al entrenar?"
  options: ["Flatten", "Dense", "Dropout", "Normalization"]
  answer: 2
  explain: "Solo actúa durante el entrenamiento."
- q: "Has exportado el modelo a ONNX. ¿Qué haces antes de usarlo en la app?"
  options: ["Nada", "Comparar sus predicciones con las del modelo original", "Reentrenarlo", "Borrar el .keras"]
  answer: 1
  explain: "La conversión puede cambiar el modelo sin avisar."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud05-redes-keras/ud05-juego/): quiz, parejas y caza de errores.
