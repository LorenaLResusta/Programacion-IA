---
title: "UD05 · Prácticas"
weight: 2
bookToc: true
---

# UD05 · Prácticas

{{< ra "RA2:b,c,d,e" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [5.1 Primera red en Keras](#práctica-51--primera-red-en-keras) | Guiada | ●○○ | 3 | RA2: b, c, d |
| [5.2 Una red para la demanda](#práctica-52--una-red-para-la-demanda) | Guiada | ●●○ | 3 | RA2: b, c, d, e |
| [5.3 Una CNN con capas predefinidas](#práctica-53--una-cnn-con-capas-predefinidas) | Guiada | ●●○ | 3 | RA2: b, c, d |
| [5.4 Retrollamadas y TensorBoard](#práctica-54--retrollamadas-y-tensorboard) | Autónoma | ●●○ | 2 | RA2: d, e |
| [5.5 Transferir un modelo preentrenado](#práctica-55--transferir-un-modelo-preentrenado) | Guiada | ●●● | 3 | RA2: b, c, d, e |
| [5.6 Exportar el modelo](#práctica-56--exportar-el-modelo) | Guiada | ●●○ | 2 | RA2: d, e |
| [Tarea del proyecto · La red de la demanda en Keras](#tarea-del-proyecto--la-red-de-la-demanda-en-keras) | Proyecto | ●●○ | 2 | RA2: b, c, d, e |
| **Total** | | | **18 h** | |

---

## Práctica 5.1 · Primera red en Keras

{{< practica num="5.1" tipo="Guiada" duracion="3 h" nivel="1" ra="RA2: b, c, d" teo="5.1 5.2 5.3" entorno="Python · TensorFlow · Keras" entrega="src/p5_1_mnist.py e informes/p5_1-primera-red.md" >}}

{{< teoria "5.1" >}}

#### Objetivo

Definir, compilar, entrenar y evaluar una red densa con la API secuencial de Keras.

#### Desarrollo

{{% steps %}}

1. **Entorno.** Instala `tensorflow`, `tensorboard`, `pandas` y `matplotlib` con `uv add`. Comprueba las versiones con `tf.__version__` y `keras.__version__`.
2. **Datos.** Carga MNIST con `keras.datasets.mnist.load_data()`. Muestra la forma de los cuatro arrays, dibuja diez imágenes con su etiqueta y normaliza los píxeles entre 0 y 1.
3. **Modelo.** Define la red secuencial del apartado 2 y comprueba con `summary()` que tiene 101 770 parámetros. Calcula a mano los de cada capa.
4. **Entrenar.** Compílala con `adam` y `sparse_categorical_crossentropy` y entrénala 5 épocas con un 10 % de validación. Dibuja las curvas de pérdida y exactitud de entrenamiento y validación.
5. **Evaluar.** Evalúa con los datos de prueba (debería rondar el 97 %). Muestra las probabilidades de `predict` para una imagen y busca diez imágenes mal clasificadas: ¿las reconocerías tú?
6. **Experimentos.** Cambia una cosa cada vez y anota el resultado: sin normalizar los píxeles, con `SGD(0.1)` en lugar de Adam, con 32 y con 512 neuronas, con una segunda capa oculta.

{{% /steps %}}

#### Lista de comprobación

- [ ] Entorno con versiones comprobadas.
- [ ] Datos explorados y normalizados.
- [ ] Parámetros calculados a mano.
- [ ] Curvas de entrenamiento dibujadas.
- [ ] Evaluación y errores analizados.
- [ ] Tabla de experimentos.

---

## Práctica 5.2 · Una red para la demanda

{{< practica num="5.2" tipo="Guiada" duracion="3 h" nivel="2" ra="RA2: b, c, d, e" teo="5.4 5.5" entorno="Python · Keras" entrega="src/red_demanda.py, modelos/demanda.keras e informes/p5_2-demanda.md" >}}

{{< teoria "5.2" >}}

#### Objetivo

Construir una red de regresión para la demanda con la API funcional y compararla con una referencia.

#### Desarrollo

{{% steps %}}

1. **Secuencial.** Descarga {{< descarga "recursos/red_demanda.py" >}} y {{< descarga "recursos/demanda.py" >}}. Ejecuta la red secuencial y anota las épocas, el error de validación y el de evaluación, junto con la referencia (media por hora y tipo de día, 2,97).
2. **Entender.** Explica qué hace la capa `Normalization` y por qué `adapt` se llama solo con los datos de entrenamiento.
3. **Funcional.** Reescribe el modelo con la API funcional y dos entradas: la hora con un `Embedding(24, 4)` y las demás variables normalizadas, como en el apartado 5. Comprueba que mejora a la secuencial (se obtuvo un MAE de 2,78).
4. **Dibujar.** Dibuja el modelo con `keras.utils.plot_model` (necesita `pydot` y Graphviz) o describe su grafo a partir de `summary()`.
5. **Probar.** Prueba con un `Embedding` también para el día de la semana, con otra dimensión del `Embedding` y con `Dropout`. Haz una tabla con todos los resultados.
6. **Guardar.** Guarda el mejor modelo en `modelos/demanda.keras`, cárgalo en otro programa y comprueba que predice lo mismo.

{{% /steps %}}

#### Lista de comprobación

- [ ] Red secuencial ejecutada y comparada con la referencia.
- [ ] `Normalization` y `adapt` explicados.
- [ ] Red funcional con dos entradas que mejora a la secuencial.
- [ ] Grafo del modelo.
- [ ] Tabla de variantes.
- [ ] Modelo guardado y cargado.

---

## Práctica 5.3 · Una CNN con capas predefinidas

{{< practica num="5.3" tipo="Guiada" duracion="3 h" nivel="2" ra="RA2: b, c, d" teo="5.4" entorno="Python · Keras" entrega="src/cnn_mnist.py e informes/p5_3-cnn.md" >}}

{{< teoria "5.3" >}}

#### Objetivo

Construir una red convolucional con capas predefinidas y compararla con una red densa.

#### Desarrollo

{{% steps %}}

1. **Ejecutar.** Descarga {{< descarga "recursos/cnn_mnist.py" >}}, ejecútalo y anota el número de parámetros (12 810), la exactitud en prueba y el tiempo por época.
2. **Capas.** Explica qué hace cada capa y calcula la forma de la salida de cada una (28 × 28 → 26 × 26 × 16 → …). Compruébalo con `summary()`.
3. **Comparar.** Compara la CNN con la red densa de la práctica 5.1 en parámetros, exactitud y tiempo.
4. **Variar.** Prueba sin `Dropout`, con `BatchNormalization` tras cada convolución y con una tercera convolución. Anota los resultados.
5. **Desplazar.** Desplaza 4 píxeles las imágenes de prueba (con `np.roll`) y evalúa las dos redes. ¿Cuál resiste mejor? Explica por qué.
6. **Filtros.** Dibuja los 16 filtros de la primera capa convolucional y la salida de esa capa para una imagen.

{{% /steps %}}

#### Lista de comprobación

- [ ] CNN ejecutada con sus cifras.
- [ ] Formas de salida calculadas.
- [ ] Comparación con la red densa.
- [ ] Tres variantes probadas.
- [ ] Prueba con imágenes desplazadas.
- [ ] Filtros y activaciones dibujados.

---

## Práctica 5.4 · Retrollamadas y TensorBoard

{{< practica num="5.4" tipo="Autónoma" duracion="2 h" nivel="2" ra="RA2: d, e" teo="5.6" entorno="Python · Keras · TensorBoard" entrega="registros/ e informes/p5_4-retrollamadas.md" >}}

{{< teoria "5.4" >}}

#### Objetivo

Controlar el entrenamiento con retrollamadas y comparar experimentos en TensorBoard.

#### Desarrollo

{{% steps %}}

1. **Parar a tiempo.** Añade a la red funcional de la demanda `EarlyStopping` con `patience=15` y `restore_best_weights=True`, y 200 épocas como máximo. ¿En qué época para?
2. **Guardar el mejor.** Añade `ModelCheckpoint` con `save_best_only=True` y comprueba que el fichero guardado tiene el error de validación más bajo.
3. **Tasa de aprendizaje.** Añade `ReduceLROnPlateau` y comprueba en la historia cuándo baja la tasa.
4. **TensorBoard.** Registra tres experimentos (tasas de aprendizaje de 10⁻², 10⁻³ y 10⁻⁴) en subcarpetas de `registros/` y ábrelos con `tensorboard --logdir registros`. Haz una captura con las curvas superpuestas.
5. **Sobreajuste.** Entrena a propósito una red demasiado grande (tres capas de 512) sin `EarlyStopping` y señala en TensorBoard dónde empieza el sobreajuste.

{{% /steps %}}

#### Lista de comprobación

- [ ] Parada temprana con la época anotada.
- [ ] Mejor modelo guardado.
- [ ] Reducción de la tasa comprobada.
- [ ] Tres experimentos comparados en TensorBoard.
- [ ] Sobreajuste localizado.

---

## Práctica 5.5 · Transferir un modelo preentrenado

{{< practica num="5.5" tipo="Guiada" duracion="3 h" nivel="3" ra="RA2: b, c, d, e" teo="5.7" entorno="Python · Keras" entrega="src/transferir.py e informes/p5_5-transferencia.md" >}}

{{< teoria "5.5" >}}

#### Objetivo

Adaptar una red preentrenada a una tarea nueva con pocas imágenes y ajustarla.

#### Desarrollo

{{% steps %}}

1. **Ejecutar.** Descarga {{< descarga "recursos/transferir.py" >}}. Descarga el conjunto de flores y los pesos de MobileNetV2 y ejecútalo. Anota los parámetros entrenables (6405) y la exactitud de validación tras la fase congelada y tras el ajuste fino.
2. **Entender.** Explica qué hacen `include_top=False`, `pooling="avg"`, `preprocess_input` y `training=False`, y por qué el ajuste fino usa una tasa de 10⁻⁵.
3. **Desde cero.** Entrena la CNN de la práctica 5.3 adaptada a imágenes de 160 × 160 × 3 con las mismas flores y el mismo número de épocas. Compara.
4. **Menos datos.** Repite la transferencia usando solo 50 fotos por clase. ¿Cuánto baja la exactitud?
5. **Errores.** Muestra la matriz de confusión y diez fotos mal clasificadas. ¿Qué clases se confunden y por qué?
6. **BiciTuria.** Describe cómo aplicarías esta técnica a las fotos de las incidencias: cuántas fotos harían falta, cómo se etiquetarían y qué datos personales podrían aparecer en ellas.

{{% /steps %}}

#### Lista de comprobación

- [ ] Transferencia ejecutada con sus cifras.
- [ ] Parámetros de la base explicados.
- [ ] Comparación con una red desde cero.
- [ ] Prueba con pocos datos.
- [ ] Matriz de confusión y errores.
- [ ] Aplicación a BiciTuria descrita.

---

## Práctica 5.6 · Exportar el modelo

{{< practica num="5.6" tipo="Guiada" duracion="2 h" nivel="2" ra="RA2: d, e" teo="5.8" entorno="Python · TensorFlow · ONNX Runtime" entrega="modelos/ e informes/p5_6-exportar.md" >}}

{{< teoria "5.6" >}}

#### Objetivo

Exportar un modelo de Keras a varios formatos y comprobar que todos predicen lo mismo.

#### Desarrollo

{{% steps %}}

1. **Exportar.** Instala `tf2onnx` y `onnxruntime` con `uv add`, descarga {{< descarga "recursos/exportar_keras.py" >}} y ejecútalo junto al `demanda.keras` de la red secuencial. Obtendrás un SavedModel, un `.tflite` y un `.onnx`.
2. **Comparar.** Comprueba que los tres formatos dan la misma predicción (20,07 viajes para la entrada del programa) y compara sus tamaños.
3. **Funcional.** Adapta el programa a tu red funcional de dos entradas. ¿Qué cambia en las entradas del modelo ONNX?
4. **Fallo.** Prueba a exportar directamente con `modelo.export("demanda.onnx", format="onnx")` y ejecuta el resultado con ONNX Runtime. Si falla, explica el error y por qué pasar por el SavedModel lo evita.
5. **Usar.** Carga tu ONNX desde Node.js o Java con el programa de la unidad 1, adaptando el nombre y la forma de la entrada.

{{% /steps %}}

#### Lista de comprobación

- [ ] Tres formatos exportados.
- [ ] Predicciones idénticas y tamaños comparados.
- [ ] Modelo de dos entradas exportado.
- [ ] Exportación directa probada y explicada.
- [ ] Modelo usado desde otro lenguaje.

---

## Tarea del proyecto · La red de la demanda en Keras

{{< practica etiqueta="Proyecto" num="UD05" tipo="Proyecto" duracion="2 h" nivel="2" ra="RA2: b, c, d, e" teo="5.5 5.8" entorno="Python · Keras" entrega="modelos/demanda.keras, modelos/demanda.onnx e informes/red-demanda.md" >}}

{{< teoria "5.P" >}}

#### Objetivo

Entregar la mejor red de la demanda, documentada y exportada.

#### Desarrollo

{{% steps %}}

1. **Modelo.** Elige tu mejor red de la práctica 5.2, entrénala con retrollamadas y guárdala.
2. **Comparar.** Compara su error de evaluación con la referencia, con el bosque aleatorio o el AutoML de la unidad 4 y con el modelo exportado en la unidad 1.
3. **Exportar.** Exporta a ONNX y comprueba que predice lo mismo que el `.keras`.
4. **Ficha.** Actualiza la ficha del modelo de la unidad 2 con la arquitectura, los datos, el error y las limitaciones.

{{% /steps %}}

#### Lista de comprobación

- [ ] Mejor red entrenada con retrollamadas.
- [ ] Comparación con los modelos anteriores.
- [ ] ONNX comprobado.
- [ ] Ficha del modelo actualizada.
