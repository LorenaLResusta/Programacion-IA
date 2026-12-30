---
title: "UD04 · Teoría"
weight: 1
bookToc: true
---

# UD04 · Entornos de modelado visual

## Resumen del tema

La responsable de operaciones de BiciTuria no programa, pero conoce los datos mejor que nadie y quiere probar ideas: ¿mejora la previsión si se tiene en cuenta la lluvia? ¿Y si se separan los fines de semana? Los **entornos de modelado visual** permiten construir un proceso de aprendizaje automático completo **arrastrando y conectando nodos**: leer los datos, limpiarlos, transformarlos, entrenar un modelo y evaluarlo, sin escribir código. En esta unidad conoces **KNIME**, **Orange**, el diseñador de **Azure Machine Learning**, **IBM SPSS Modeler** y las herramientas de **AutoML**, y valoras cuándo conviene el modelado visual y cuándo el código.

{{< ra "RA2:b,c,e" >}}

> [!TIP]
> **Desde cero.** Un flujo visual es como una cadena de montaje dibujada: cada máquina (nodo) hace una sola tarea y pasa el resultado a la siguiente por una cinta (conexión). Si una máquina falla, se ve en qué punto de la cadena está el problema, y se puede cambiar una pieza sin rehacer toda la fábrica.

### Objetivos de aprendizaje

- Describir qué es un entorno de modelado y cómo se organiza un flujo de nodos.
- Recolectar y manipular datos con nodos de lectura, limpieza y transformación.
- Aplicar algoritmos y modelos predefinidos sin programar.
- Evaluar los resultados de un modelo dentro del flujo.
- Comparar entornos visuales, AutoML y código, y elegir el adecuado.

---

## 1. Qué es un entorno de modelado

Un **entorno de modelado** es una herramienta para construir, entrenar y evaluar modelos. Los hay de tres tipos:

| Tipo | Cómo se trabaja | Ejemplos |
|---|---|---|
| **Visual** | Se dibuja un flujo de nodos conectados | KNIME, Orange, diseñador de Azure ML, SPSS Modeler, RapidMiner (Altair AI Studio) |
| **Código** | Se programa en cuadernos o scripts | Jupyter con scikit-learn, TensorFlow, PyTorch |
| **Automático** | Se dan los datos y el objetivo, y la herramienta prueba modelos | FLAML, AutoGluon, AutoML de los proveedores en la nube |

Muchas herramientas combinan los tres: KNIME y Orange admiten nodos con código Python, y los entornos en la nube ofrecen diseñador visual, cuadernos y AutoML en el mismo espacio de trabajo.

Los entornos visuales permiten que trabajen con datos personas que **conocen el negocio** pero no programan, hacen el proceso **visible y documentado** (el flujo es su propio diagrama) y reducen errores de programación. A cambio, los flujos complejos se vuelven difíciles de leer, el control de versiones es peor que con código y algunas técnicas avanzadas no tienen nodo.

{{< practicas "4.1" >}}

## 2. Nodos y flujos

Un **{{< g "nodo_flujo" "nodo" >}}** es una caja que realiza una operación: leer un fichero, filtrar filas, entrenar un modelo. Tiene **puertos de entrada** y **de salida**, y se **configura** con un cuadro de diálogo. Los nodos se conectan para formar un **flujo de trabajo** (*workflow*) que los datos recorren de izquierda a derecha.

En KNIME, cada nodo tiene un **semáforo**: rojo (sin configurar), amarillo (configurado, sin ejecutar) y verde (ejecutado). Al ejecutar un nodo se ejecutan los anteriores que hagan falta, y el resultado de cada uno se puede **inspeccionar** en cualquier momento: es la gran ventaja para entender qué le pasa a los datos.

Los nodos se agrupan por familias:

| Familia | Para qué | Nodos de KNIME |
|---|---|---|
| Lectura y escritura | Recolectar datos de ficheros, bases de datos o web | CSV Reader, JSON Reader, DB Query Reader, CSV Writer |
| Manipulación | Filtrar, unir, agrupar, transformar | Row Filter, Column Filter, Joiner, GroupBy, Math Formula, Expression |
| Fechas | Convertir y descomponer fechas | String to Date&Time, Round Date&Time, Extract Date&Time Fields |
| Calidad | Valores ausentes y atípicos | Missing Value, Numeric Outliers |
| Modelado | Entrenar y aplicar modelos | Random Forest Learner y Predictor, Linear Regression Learner |
| Evaluación | Medir el error | Numeric Scorer, Scorer, ROC Curve |
| Visualización | Gráficos e informes | Line Plot, Bar Chart, Scatter Plot |

Los nodos que se repiten se agrupan en **metanodos** o **componentes**, que se reutilizan como un nodo más.

{{< ilustra id="ud04-nodos" alt="Un flujo visual: cada caja es un paso y los cables llevan la tabla de una a otra. Leer CSV, filtrar, partir en dos, entrenar y evaluar." pie="Cada caja hace una cosa y el cable lleva los datos." >}}

{{< practicas "4.2" >}}

## 3. Recolección y manipulación de datos

La primera parte de cualquier flujo prepara los datos. Para pasar de los viajes individuales de BiciTuria a una tabla de **viajes por hora**, el flujo hace lo mismo que el código de la unidad 1, pero con nodos:

1. **CSV Reader** lee `viajes.csv` (90 000 viajes) y detecta los tipos; la columna `inicio` debe quedar como fecha y hora.
2. **Round Date&Time** redondea `inicio` hacia abajo a la hora.
3. **GroupBy** agrupa por la hora redondeada y cuenta los viajes de cada grupo.
4. **CSV Reader** lee el tiempo (o **JSON Reader** con la ruta `$.datos[*]` seguido de **JSON to Table**, si se parte del JSON) y **Joiner** une las dos tablas por la hora.
5. **Extract Date&Time Fields** saca la hora del día y el día de la semana, y **Expression** o **Math Formula** crea `finde` (1 si es sábado o domingo).
6. **Lag Column** añade los viajes de la hora anterior (`lag1`) y los del día anterior (`lag24`); **Missing Value** o **Row Filter** quita las primeras filas, que no tienen retardo.

El resultado son unas 8600 filas, una por hora, con una media de 10,3 viajes por hora. Cada paso se comprueba abriendo la tabla de salida del nodo.

{{< animacion titulo="Un flujo de nodos" alto="270" >}}
nodos:
  - {id: r1, x: 80, y: 70, t: "CSV Reader: viajes", forma: caja, w: 145, h: 44, c: 1}
  - {id: r2, x: 80, y: 180, t: "CSV Reader: tiempo", forma: caja, w: 145, h: 44, c: 1}
  - {id: g, x: 240, y: 70, t: "GroupBy por hora", forma: caja, w: 130, h: 44, c: 1}
  - {id: j, x: 365, y: 125, t: "Joiner", forma: caja, w: 100, h: 44, c: 1}
  - {id: p, x: 465, y: 125, t: "Partir", forma: caja, w: 80, h: 44, c: 3}
  - {id: l, x: 575, y: 70, t: "Learner", forma: caja, w: 100, h: 44, c: 2}
  - {id: s, x: 565, y: 185, t: "Predictor y Scorer", forma: caja, w: 140, h: 44, c: 2}
  - {id: m, x: 350, y: 250, t: "", forma: texto, w: 640, h: 20}
flechas:
  - {id: f1, de: r1, a: g}
  - {id: f2, de: g, a: j}
  - {id: f3, de: r2, a: j}
  - {id: f4, de: j, a: p}
  - {id: f5, de: p, a: l}
  - {id: f6, de: p, a: s}
  - {id: f7, de: l, a: s}
pasos:
  - texto: "Los nodos de **lectura** recolectan los datos: los viajes y el tiempo."
    mostrar: [r1, r2, m]
    resaltar: [r1, r2]
    cambiar: {m: "Recolectar"}
  - texto: "Los nodos de **manipulación** agrupan los viajes por hora y los unen con el tiempo."
    mostrar: [g, j, f1, f2, f3]
    resaltar: [g, j]
    cambiar: {m: "Manipular: una fila por hora"}
  - texto: "Se **parte** la tabla en orden cronológico: los primeros meses para entrenar, los últimos para evaluar."
    mostrar: [p, f4]
    resaltar: [p]
    cambiar: {m: "Entrenar con el pasado, evaluar con el futuro"}
  - texto: "El **Learner** entrena un modelo predefinido; el **Predictor** lo aplica a los datos de evaluación y el **Scorer** mide el error."
    mostrar: [l, s, f5, f6, f7]
    resaltar: [l, s]
    viaje: [{de: l, a: s, t: "modelo", c: 2}]
    cambiar: {m: "Modelar y evaluar"}
{{< /animacion >}}

{{< practicas "4.3" >}}

## 4. Algoritmos y modelos predefinidos

Los entornos visuales incluyen **algoritmos ya programados** como nodos. En KNIME, casi todos van en pareja: un **Learner**, que entrena el modelo con unos datos, y un **Predictor**, que lo aplica a otros. El modelo viaja entre los dos por un puerto especial (cuadrado en KNIME).

| Tarea | Algoritmos habituales en nodos |
|---|---|
| Regresión | Regresión lineal, árbol de regresión, bosque aleatorio, *gradient boosting* |
| Clasificación | Árbol de decisión, bosque aleatorio, regresión logística, k vecinos, Naive Bayes, red neuronal |
| Agrupamiento | k-medias, DBSCAN, jerárquico |
| Series temporales | Retardos, ARIMA, suavizado |
| Texto | Preprocesado, bolsa de palabras, *embeddings* (extensiones) |

Antes de entrenar hay que **partir** los datos. En KNIME el nodo **Table Partitioner** (antes Partitioning) permite partir al azar, estratificado o **tomando las primeras filas**. Para una serie temporal como la demanda se toman las primeras: entrenar con el pasado y evaluar con el futuro, como en la unidad 3 de Sistemas de aprendizaje automático. Partir al azar mezcla horas vecinas en entrenamiento y evaluación y da un error engañosamente bajo.

Los nodos de modelado también se configuran: número de árboles, profundidad, columnas de entrada y columna objetivo. Los valores por defecto suelen ser razonables, pero no óptimos.

{{< practicas "4.4" >}}

## 5. Evaluación de resultados

El nodo **Numeric Scorer** compara la columna real con la predicha y calcula el **error absoluto medio** (MAE), el error cuadrático medio y el coeficiente R². Para clasificación, **Scorer** da la matriz de confusión y la exactitud, y **ROC Curve**, la curva ROC.

Con la tabla por horas, las variables `hora`, `finde`, `temp`, `lluvia_mm`, `lag1` y `lag24`, y el 75 % inicial para entrenar (hasta principios de octubre), estos son los resultados en el 25 % final, obtenidos con Orange:

| Modelo | MAE (viajes por hora) | R² |
|---|---|---|
| Media de cada hora (sin modelo) | 3,19 | — |
| Media de cada hora y tipo de día (sin modelo) | 2,91 | — |
| Regresión lineal | 3,64 | 0,64 |
| Árbol de regresión | 3,84 | 0,57 |
| Bosque aleatorio | 2,85 | 0,77 |

Dos lecciones. La primera: comparar siempre con una **referencia sin modelo**; un modelo que no la mejora no aporta nada. La segunda: la regresión lineal trata la hora como un número (las 23 «valen» más que las 8), y por eso falla; el modelado visual no evita pensar en cómo se representan los datos.

Las cifras cambian un poco de una herramienta a otra (cada una implementa los algoritmos con sus propios valores por defecto), pero las conclusiones son las mismas.

{{< practicas "4.5" >}}

## 6. KNIME, Orange, Azure ML y SPSS Modeler

| Herramienta | Licencia | Dónde se ejecuta | Destaca en |
|---|---|---|---|
| **KNIME Analytics Platform** | Libre (GPL) y gratuita; servicios de pago para equipos | Escritorio (Windows, macOS, Linux) | Miles de nodos, integración con bases de datos, Python, R y Spark |
| **Orange** | Libre (GPL) | Escritorio; es una aplicación Python | Enseñanza y exploración visual; muy fácil de empezar |
| **Diseñador de Azure Machine Learning** | De pago por uso | Navegador, en la nube de Azure | Integración con el resto de Azure; publicar el modelo como servicio |
| **IBM SPSS Modeler** | Comercial | Escritorio y nube (watsonx) | Tradición en estadística y minería de datos en empresas |
| **Altair AI Studio** (antes RapidMiner) | Comercial con versión educativa | Escritorio | Procesos de minería de datos y AutoML |

**Orange** organiza los nodos (*widgets*) en un lienzo igual que KNIME, pero los widgets de visualización se actualizan al instante cuando cambian los datos, lo que lo hace ideal para explorar. Como está hecho en Python, sus modelos son los de scikit-learn y se pueden usar también desde código:

```python
from Orange.data import Domain, ContinuousVariable, Table
from Orange.regression import RandomForestRegressionLearner
from Orange.evaluation import TestOnTestData, MAE

dominio = Domain([ContinuousVariable(v) for v in variables], ContinuousVariable("viajes"))
entreno = Table.from_numpy(dominio, tr[variables].values, tr.viajes.values)
prueba = Table.from_numpy(dominio, te[variables].values, te.viajes.values)
res = TestOnTestData()(entreno, prueba, [RandomForestRegressionLearner(n_estimators=100)])
print(MAE(res))
```

{{< practicas "4.6" >}}

## 7. AutoML

El **{{< g "automl" "AutoML" >}}** (aprendizaje automático automatizado) prueba por sí solo varios algoritmos e hiperparámetros dentro de un **presupuesto de tiempo** y devuelve el mejor según la métrica elegida. Lo ofrecen los proveedores en la nube, KNIME (componente AutoML), Altair AI Studio y bibliotecas abiertas como **FLAML** o **AutoGluon**.

```python
from flaml import AutoML

automl = AutoML()
automl.fit(tr[variables], tr.viajes, task="regression", metric="mae",
           time_budget=60, eval_method="holdout", split_type="time")
print(automl.best_estimator, automl.best_loss)
```

En 60 segundos FLAML probó bosques, *extra trees*, XGBoost, LightGBM y regresión por descenso de gradiente, eligió **LightGBM** y obtuvo un MAE de **2,80** en los meses finales: algo mejor que el bosque aleatorio del flujo (2,85) y que la referencia (2,91). Es una mejora pequeña, porque buena parte del error es ruido que ningún modelo puede predecir.

AutoML ahorra tiempo en la búsqueda, pero **no** decide qué datos usar, cómo partirlos, qué variables crear, qué métrica importa al negocio ni si el resultado es justo. Esas decisiones siguen siendo humanas.

{{< practicas "4.7" >}}

## 8. Cuándo conviene el modelado visual

| Situación | Mejor opción |
|---|---|
| Explorar datos nuevos y probar ideas rápido | Visual (Orange, KNIME) |
| Equipo con perfiles de negocio que no programan | Visual |
| Procesos repetitivos de preparación de datos | Visual o código |
| Buscar el mejor modelo clásico para una tabla | AutoML |
| Redes neuronales a medida, investigación | Código |
| Integración en una aplicación, pruebas automáticas, control de versiones | Código |
| Mucho volumen de datos | Código o visual conectado a Spark o a la base de datos |

En la práctica se combinan: se explora en un entorno visual, se busca con AutoML y se pasa a código lo que va a producción. KNIME y Orange también pueden **generar** o ejecutar código Python dentro del flujo, y los asistentes de programación (unidad 6) acercan el código a quien empieza.

{{< practicas "4.8" >}}

## Autoevaluación

{{< quiz >}}
- q: "En KNIME, ¿qué indica un nodo con el semáforo en amarillo?"
  options: ["Que ha fallado", "Que está configurado pero no se ha ejecutado", "Que se ha ejecutado bien", "Que está desactivado"]
  answer: 1
  explain: "Rojo sin configurar, amarillo configurado, verde ejecutado."
- q: "¿Qué pareja de nodos entrena un modelo y lo aplica a otros datos?"
  options: ["Reader y Writer", "Learner y Predictor", "GroupBy y Joiner", "Scorer y Plot"]
  answer: 1
  explain: "El modelo viaja del Learner al Predictor."
- q: "¿Cómo debe partirse la tabla de demanda por horas?"
  options: ["Al azar", "Tomando las primeras filas para entrenar y las últimas para evaluar", "Estratificada por barrio", "No hace falta partirla"]
  answer: 1
  explain: "Es una serie temporal: se entrena con el pasado."
- q: "La regresión lineal obtuvo un MAE de 3,64 y la media de cada hora y tipo de día, 2,91. ¿Qué concluyes?"
  options: ["Que la lineal es mejor", "Que la lineal no aporta nada sobre una referencia sin modelo", "Que hay que quitar la referencia", "Que el MAE no sirve"]
  answer: 1
  explain: "Siempre hay que comparar con una referencia."
- q: "¿Qué NO hace el AutoML por ti?"
  options: ["Probar algoritmos", "Ajustar hiperparámetros", "Decidir qué métrica importa al negocio y si el resultado es justo", "Respetar un presupuesto de tiempo"]
  answer: 2
  explain: "Las decisiones de fondo siguen siendo humanas."
- q: "¿Cuándo es preferible el código al modelado visual?"
  options: ["Para explorar datos por primera vez", "Para integrar el modelo en una aplicación con pruebas y control de versiones", "Cuando el equipo no programa", "Nunca"]
  answer: 1
  explain: "El código se versiona y se prueba mejor."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud04-modelado-visual/ud04-juego/): quiz, parejas y caza de errores.
