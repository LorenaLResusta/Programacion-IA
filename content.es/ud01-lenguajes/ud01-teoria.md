---
title: "UD01 · Teoría"
weight: 1
bookToc: true
---

# UD01 · Programas y lenguajes para la IA

## Resumen del tema

El predictor de demanda de BiciTuria se entrenó en Python, pero la app de las furgonetas está escrita en Java y la web, en JavaScript. ¿Hay que reescribir el modelo en cada lenguaje? ¿Por qué casi toda la IA se hace en Python si Java o JavaScript son más rápidos en muchas tareas? En esta unidad repasas la **estructura y las etapas** de un programa, comparas las **características** de los lenguajes según el tipo de aplicación y valoras **Python, R, Java y JavaScript con Node.js** para la inteligencia artificial: sus bibliotecas, su rendimiento, sus herramientas y su soporte. Terminas usando el mismo modelo desde los tres lenguajes.

{{< ra "RA1:a,b,c,d,e" >}}

> [!TIP]
> **Desde cero.** Los lenguajes de programación son como herramientas de un taller: con un destornillador se puede clavar un clavo, pero el martillo va mejor. Para la IA, lo que más pesa no es el lenguaje en sí, sino las **bibliotecas** que ya existen en él: nadie programa una red neuronal desde cero si puede usar una que ya está probada y optimizada.

### Objetivos de aprendizaje

- Identificar la estructura de un programa informático y sus etapas de desarrollo.
- Valorar las características de los lenguajes según el tipo de aplicación.
- Valorar las características de los lenguajes para el desarrollo de IA.
- Determinar el lenguaje más apropiado para una aplicación, y para una aplicación de IA.

---

## 1. El programa informático y sus etapas

Un **{{< g "programa" "programa informático" >}}** es un conjunto de instrucciones que transforma una **entrada** en una **salida** mediante un **proceso**. Este programa en Python cuenta los viajes de BiciTuria que empiezan en cada hora del día:

```python
import csv, time                                   # 1. importar bibliotecas
from collections import Counter

t = time.perf_counter()
with open("datos/viajes.csv", encoding="utf-8") as f:                      # 2. entrada
    horas = Counter(int(fila["inicio"][11:13]) for fila in csv.DictReader(f))   # 3. proceso
print([horas[h] for h in range(24)])                                       # 4. salida
print(f"{(time.perf_counter() - t) * 1000:.0f} ms")
```

Casi todos los programas tienen las mismas piezas: **declaraciones** e importaciones, **datos** (variables y estructuras), **control** (condiciones y bucles), **funciones** que agrupan pasos reutilizables, **entrada y salida**, y **tratamiento de errores**.

Un programa no se escribe de golpe. Pasa por unas **etapas**:

| Etapa | Qué se hace | En el predictor de demanda |
|---|---|---|
| Análisis | Qué debe hacer y con qué datos | Predecir los viajes de la próxima hora con un error menor que la media |
| Diseño | Cómo se organiza: módulos, datos, interfaces | Un módulo de datos, uno de modelo y una API |
| Codificación | Escribir el código en un lenguaje | Python con pandas y scikit-learn |
| Pruebas | Comprobar que funciona y que no se rompe | Pruebas automáticas y validación del modelo |
| Despliegue | Ponerlo en uso | Un servicio en un contenedor |
| Mantenimiento | Corregir, mejorar, reentrenar | Revisar el error cada mes |

Para ejecutarse, el código se traduce a instrucciones de la máquina. En los lenguajes **{{< g "compilado" "compilados" >}}** (C, Rust, Go) se traduce antes, una vez; en los **interpretados** (Python, R) se ejecuta línea a línea; y muchos, como Java o JavaScript, combinan las dos cosas: se compilan a un código intermedio que una máquina virtual optimiza mientras se ejecuta (compilación **JIT**).

{{< ilustra id="ud01-compilar" alt="Lenguaje compilado: el código se traduce entero una vez y queda un programa que se ejecuta. Lenguaje interpretado: el intérprete lee y ejecuta el código línea a línea cada vez." pie="Traducir todo antes, o ir traduciendo sobre la marcha." >}}

{{< practicas "1.1" >}}

## 2. Características de los lenguajes y tipo de aplicación

Cada lenguaje se diseñó con unos objetivos y destaca en unas aplicaciones:

| Característica | Qué significa | Ejemplos |
|---|---|---|
| **{{< g "paradigma" "Paradigma" >}}** | Cómo se organiza el código | Orientado a objetos (Java), funcional (Haskell), multiparadigma (Python, JavaScript) |
| **{{< g "tipado" "Tipado" >}}** | Cuándo se comprueban los tipos | Estático (Java, TypeScript) o dinámico (Python, R, JavaScript) |
| Gestión de memoria | Quién libera la memoria | Automática con recolector (Java, Python) o manual (C) |
| Concurrencia | Cómo hace varias cosas a la vez | Hilos (Java), asincronía (Node.js), procesos (Python) |
| Portabilidad | Dónde se ejecuta | La JVM en cualquier sistema; JavaScript en cualquier navegador |
| Ecosistema | Bibliotecas, herramientas y comunidad | npm (JavaScript), Maven (Java), PyPI (Python), CRAN (R) |

| Tipo de aplicación | Lenguajes habituales | Por qué |
|---|---|---|
| Web (interfaz) | JavaScript, TypeScript | Es lo que entienden los navegadores |
| Web (servidor) | Java, JavaScript (Node.js), Python, PHP, Go | Ecosistemas maduros para servicios |
| Móvil | Kotlin, Swift, Dart | Lenguajes oficiales de cada plataforma |
| Empresa y banca | Java, C# | Tipado estático, rendimiento estable, mucho código existente |
| Análisis de datos e IA | Python, R | Bibliotecas de datos, estadística y aprendizaje |
| Sistemas y dispositivos | C, C++, Rust | Control fino de la memoria y del hardware |

{{< practicas "1.2" >}}

## 3. Qué necesita la IA de un lenguaje

Para la IA importan sobre todo cuatro cosas:

1. **Bibliotecas.** Que existan, probadas y mantenidas, las piezas necesarias: tablas, cálculo numérico, aprendizaje automático, redes neuronales, lenguaje, visión.
2. **Rendimiento en ejecución.** Entrenar modelos supone millones de operaciones. Lo que cuenta es dónde se hacen: Python es lento en bucles, pero NumPy, PyTorch o TensorFlow ejecutan el cálculo pesado en C, C++ o en la GPU. Sumar el cuadrado de los 90 000 kilómetros de los viajes con un bucle de Python tarda unos 5 ms; con NumPy, unos 0,16 ms, **35 veces menos**.
3. **Herramientas.** Cuadernos interactivos para explorar, depuradores, visualización, gestión de experimentos y de entornos.
4. **Soporte.** Comunidad, documentación, ejemplos, cursos y respuestas a los problemas. Y empleo: los equipos buscan perfiles en el lenguaje que ya usan.

A estas se suman la **facilidad de despliegue** (¿cómo llega el modelo a la app o a la web?) y la **integración** con los sistemas que ya tiene la empresa.

{{< practicas "1.3" >}}

## 4. Python

Python es el lenguaje dominante en IA. Es interpretado, de tipado dinámico y muy legible, y tiene el ecosistema de IA más completo. Cada {{< g "biblioteca" "biblioteca" >}} se instala con su versión dentro de un {{< g "entorno_virtual" "entorno virtual" >}} del proyecto (con `uv add` o `pip`), para que dos proyectos no se pisen las dependencias:

| Área | Bibliotecas |
|---|---|
| Datos | NumPy, pandas, Polars |
| Aprendizaje automático | scikit-learn, XGBoost, LightGBM |
| Aprendizaje profundo | PyTorch, TensorFlow y Keras, JAX |
| Lenguaje y visión | spaCy, Hugging Face Transformers, OpenCV |
| Servicios | FastAPI, Flask |
| Herramientas | Jupyter, MLflow, uv |

Sus puntos débiles son la velocidad de los bucles escritos en Python puro y la dificultad para ejecutarse en navegadores y móviles. Se resuelven usando bibliotecas escritas en lenguajes compilados y exportando los modelos a formatos portables.

{{< practicas "1.4" >}}

## 5. R

R nació para la estadística. Trabaja de forma natural con tablas (*data frames*), fórmulas y gráficos, y tiene miles de paquetes en CRAN para estadística, econometría, bioinformática y visualización. El mismo modelo lineal de la demanda por hora y fin de semana en R:

```r
v <- read.csv("datos/viajes.csv")
v$hora <- substr(v$inicio, 1, 13)                       # "2026-03-10 08"
d <- aggregate(id ~ hora, data = v, FUN = length)       # viajes por hora
names(d)[2] <- "viajes"
d$h <- factor(as.integer(substr(d$hora, 12, 13)))
d$finde <- format(as.Date(substr(d$hora, 1, 10)), "%u") %in% c("6", "7")
m <- lm(viajes ~ h + finde, data = d)
summary(m)$r.squared        # 0,678
```

Da exactamente los mismos coeficientes que scikit-learn en Python (R² = 0,678; a las 8 hay 21,77 viajes más que a medianoche; el fin de semana, 3,08 menos). R destaca en análisis estadístico, informes reproducibles (R Markdown, Quarto) y paneles interactivos (Shiny); se usa menos para aprendizaje profundo y para poner modelos en servicios.

{{< practicas "1.5" >}}

## 6. Java

Java es compilado a bytecode y se ejecuta en la **{{< g "jvm" "máquina virtual de Java" >}}**, con tipado estático y un rendimiento alto y estable en programas que funcionan mucho tiempo. Es el lenguaje de muchas aplicaciones de empresa, de Android (junto con Kotlin) y de herramientas de big data como Hadoop, Spark o Kafka.

Para IA tiene bibliotecas como **Weka** (aprendizaje automático clásico, con interfaz gráfica), **Deeplearning4j**, **Tribuo** y **DJL**, y puede ejecutar modelos entrenados en Python con **ONNX Runtime**. Su papel habitual no es entrenar, sino **integrar** modelos en aplicaciones de empresa ya existentes:

```java
OrtEnvironment entorno = OrtEnvironment.getEnvironment();
try (OrtSession sesion = entorno.createSession("demanda.onnx", new OrtSession.SessionOptions())) {
    float[][] fila = {{8f, 1f, 15.0f, 12f, 20f, 22f}};   // hora, día, temp., lag1, lag24, lag168
    try (OnnxTensor x = OnnxTensor.createTensor(entorno, fila);
         OrtSession.Result r = sesion.run(Map.of("X", x))) {
        float[][] y = (float[][]) r.get(0).getValue();
        System.out.printf("viajes previstos: %.1f%n", y[0][0]);   // 20,8
    }
}
```

{{< practicas "1.6" >}}

## 7. JavaScript y Node.js

JavaScript es el lenguaje de los navegadores, y con **{{< g "nodejs" "Node.js" >}}** también de los servidores. Es dinámico, asíncrono y trabaja con **JSON** de forma nativa, el formato en que viajan casi todos los datos de las API de IA.

Para IA tiene **TensorFlow.js** (entrenar y ejecutar redes en el navegador o en Node.js), **ONNX Runtime Web** y **ONNX Runtime Node**, y bibliotecas para llamar a servicios de IA. Ejecutar el modelo **en el navegador** tiene ventajas claras: no hay que enviar los datos a un servidor (privacidad), responde sin esperar a la red y no cuesta servidor. El mismo modelo desde Node.js:

```javascript
import * as ort from "onnxruntime-node";
const sesion = await ort.InferenceSession.create("demanda.onnx");
const fila = Float32Array.from([8, 1, 15.0, 12, 20, 22]);
const salida = await sesion.run({ X: new ort.Tensor("float32", fila, [1, 6]) });
console.log("viajes previstos:", salida[sesion.outputNames[0]].data[0].toFixed(1));   // 20.8
```

Otros lenguajes con presencia en IA son **C++** (el motor de casi todas las bibliotecas), **Julia** (cálculo científico rápido), **Rust** (herramientas modernas y seguras), **Go** (servicios) y **Scala** (Spark).

{{< practicas "1.7" >}}

## 8. Elegir el lenguaje

Para una aplicación de IA, la elección se hace por partes, porque cada parte tiene necesidades distintas:

{{< animacion titulo="Un modelo, tres lenguajes" alto="250" >}}
nodos:
  - {id: py, x: 90, y: 110, t: "Python: entrenar", forma: caja, w: 140, h: 50, c: 1}
  - {id: on, x: 280, y: 110, t: "demanda.onnx", forma: cilindro, w: 120, h: 60, c: 3}
  - {id: js, x: 480, y: 50, t: "JavaScript: web", forma: caja, w: 140, h: 44, c: 2}
  - {id: ja, x: 480, y: 170, t: "Java: app de furgonetas", forma: caja, w: 170, h: 44, c: 2}
  - {id: m, x: 290, y: 230, t: "", forma: texto, w: 540, h: 20}
flechas:
  - {id: f1, de: py, a: on}
  - {id: f2, de: on, a: js}
  - {id: f3, de: on, a: ja}
pasos:
  - texto: "El modelo se **entrena en Python**, donde están las bibliotecas y las herramientas de datos."
    mostrar: [py, m]
    cambiar: {m: "Entrenar donde están las bibliotecas"}
  - texto: "Se **exporta** a ONNX, un formato abierto que guarda la estructura y los pesos del modelo, sin depender de Python."
    mostrar: [on, f1]
    resaltar: [on]
    cambiar: {m: "Exportar a un formato portable"}
  - texto: "La **web** lo ejecuta en el navegador o en Node.js con ONNX Runtime, y la **app de las furgonetas** lo usa desde Java. Las tres predicciones son idénticas: 20,8 viajes."
    mostrar: [js, ja, f2, f3]
    resaltar: [js, ja]
    cambiar: {m: "Usar el modelo donde haga falta"}
{{< /animacion >}}

| Criterio | Python | R | Java | JavaScript / Node.js |
|---|---|---|---|---|
| Bibliotecas de IA | Muy completas | Estadística muy completa | Correctas | Crecientes |
| Entrenar modelos | Muy adecuado | Adecuado (clásicos) | Posible | Posible (redes pequeñas) |
| Integrar en empresa | Bien (API) | Limitado | Muy adecuado | Muy adecuado (web) |
| Ejecutar en el navegador | No directamente | No | No | Sí |
| Rendimiento sin bibliotecas | Bajo | Bajo | Alto | Medio-alto |
| Curva de aprendizaje | Suave | Media | Media | Suave |

Contar los viajes por hora con un programa equivalente en cada lenguaje, leyendo el CSV a mano, tardó en el equipo del aula unos 75 ms en Node.js, 150 ms en Python, 260 ms en Java y 330 ms en R. Con un fichero tan pequeño pesa más el **arranque** (la JVM, cargar el intérprete) que el cálculo: las medidas de rendimiento solo valen con el tamaño real del problema.

**Regla práctica**: se entrena y se experimenta en Python (o en R si el trabajo es estadístico), se exporta el modelo a un formato portable o se sirve con una API, y se integra en el lenguaje de la aplicación que lo va a usar.

{{< practicas "1.8" >}}

## Autoevaluación

{{< quiz >}}
- q: "¿En qué etapa se decide que el predictor tendrá un módulo de datos, uno de modelo y una API?"
  options: ["Análisis", "Diseño", "Codificación", "Despliegue"]
  answer: 1
  explain: "El diseño organiza el programa en piezas e interfaces."
- q: "¿Qué hace la compilación JIT de Java y JavaScript?"
  options: ["Traduce todo antes de ejecutar", "Optimiza el código intermedio mientras el programa se ejecuta", "Ejecuta línea a línea sin optimizar", "Convierte el código en Python"]
  answer: 1
  explain: "Combina compilación e interpretación."
- q: "¿Por qué Python domina en IA si sus bucles son lentos?"
  options: ["Porque es compilado", "Porque sus bibliotecas hacen el cálculo pesado en C, C++ o GPU y tiene el mejor ecosistema", "Porque es el más antiguo", "Porque lo exige el BOE"]
  answer: 1
  explain: "Con NumPy la misma suma fue 35 veces más rápida que con un bucle."
- q: "¿Qué lenguaje elegirías para ejecutar el modelo en el navegador del usuario?"
  options: ["R", "Java", "JavaScript", "C"]
  answer: 2
  explain: "Con TensorFlow.js u ONNX Runtime Web."
- q: "¿Para qué sirve exportar un modelo a ONNX?"
  options: ["Para entrenarlo más rápido", "Para usarlo desde otros lenguajes y entornos sin depender de Python", "Para cifrarlo", "Para que ocupe más"]
  answer: 1
  explain: "El mismo fichero se ejecuta en Python, JavaScript y Java."
- q: "Node.js cuenta los viajes en 75 ms y Java en 260 ms. ¿Qué concluyes?"
  options: ["Que Java es siempre más lento", "Que con datos pequeños pesa más el arranque; hay que medir con el tamaño real", "Que hay que usar Node.js para todo", "Que R es el mejor"]
  answer: 1
  explain: "Las medidas de rendimiento dependen del tamaño del problema."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud01-lenguajes/ud01-juego/): quiz, parejas y caza de errores.
