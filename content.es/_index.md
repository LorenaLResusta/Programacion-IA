---
title: "Programación de inteligencia artificial"
weight: 1
bookToc: true
---

# Programación de inteligencia artificial

> [!NOTE]
> **Este módulo pertenece al curso de especialización** **Inteligencia artificial y big data** ([RD 279/2021](https://www.boe.es/buscar/act.php?id=BOE-A-2021-7686)). No confundir con los otros dos cursos de IA: los tienes [más abajo](#los-cursos-de-especialización).

Apuntes y prácticas del módulo **5073 · Programación de inteligencia artificial**, del curso de especialización de grado superior **Inteligencia artificial y big data** (familia profesional Informática y Comunicaciones), establecido por el [Real Decreto 279/2021](https://www.boe.es/buscar/act.php?id=BOE-A-2021-7686). 210 horas en la Comunitat Valenciana (Decreto 95/2026), 12 ECTS. Curso **2026/27**.

Este módulo convierte la IA en aplicaciones y la sitúa en la empresa. Comparas lenguajes de programación para IA y formatos de datos, consumes plataformas y servicios de IA, modelas con herramientas visuales y con TensorFlow y Keras, construyes una aplicación completa, y evalúas cómo la convergencia tecnológica (IoT, nube, blockchain) y la automatización cambian los negocios. Todo alrededor de BiciTuria.

| Característica | Valor |
|---|---|
| **Duración** | **210 horas** · 84 h de teoría y 126 h de prácticas (110 h en el BOE) |
| **Resultados de aprendizaje** | 4 (RA1 a RA4). Consulta la [guía](/guia/ra-ce/) |
| **Acceso al curso** | Técnico Superior en ASIR, DAM, DAW y otros títulos de la familia |
| **Profesorado** | Informática |
| **Lenguajes y herramientas** | Python · R · Java · JavaScript y Node.js · KNIME y Orange · Keras y TensorFlow · FastAPI · Docker · MQTT |
| **Proyecto común** | [BiciTuria](/guia/proyecto/), un servicio ficticio de bicicleta compartida con datos sintéticos |

> [!NOTE]
> Se da por sabido programar en Python y conocer los fundamentos del aprendizaje automático. Si no los tienes frescos, repasa [Sistemas de aprendizaje automático](https://lorenalresusta.github.io/Sistemas-AA/). El [portal de FP](https://lorenalresusta.github.io/FP/) reúne todas las asignaturas y cursos.

## El hilo del módulo

```mermaid
flowchart LR
    A[Lenguajes · UD01] --> B[Marcado y formatos · UD02]
    B --> C[Plataformas y servicios · UD03]
    C --> D[Modelado visual · UD04]
    C --> E[Redes con Keras · UD05]
    D --> F[Aplicación completa · UD06]
    E --> F
    F --> G[Convergencia<br/>IoT, nube, blockchain · UD07]
    G --> H[Automatización<br/>y negocio · UD08]
```

## Unidades didácticas

<div class="sad-cards">
  <div class="sad-card"><span class="sad-card-ra">RA1 · 30 h</span><h3>UD01 · Programas y lenguajes para la IA</h3><p>Estructura y etapas de un programa, características de los lenguajes, y Python, R, Java y JavaScript/Node.js para inteligencia artificial: bibliotecas, rendimiento, herramientas y soporte.</p><div class="sad-card-links"><a href="ud01-lenguajes/ud01-teoria/">Teoría</a> · <a href="ud01-lenguajes/ud01-practicas/">Prácticas</a> · <a href="ud01-lenguajes/ud01-juego/">Juego</a></div></div>
  <div class="sad-card"><span class="sad-card-ra">RA1 · 20 h</span><h3>UD02 · Lenguajes de marcado y formatos de datos</h3><p>HTML, XML, JSON, YAML y Markdown: qué información guardan sus etiquetas y estructuras, cómo se validan con esquemas y cómo se usan para describir datos, modelos y configuraciones de IA.</p><div class="sad-card-links"><a href="ud02-marcado/ud02-teoria/">Teoría</a> · <a href="ud02-marcado/ud02-practicas/">Prácticas</a> · <a href="ud02-marcado/ud02-juego/">Juego</a></div></div>
  <div class="sad-card"><span class="sad-card-ra">RA2 · 25 h</span><h3>UD03 · Plataformas y servicios de IA</h3><p>Bibliotecas, servicios en la nube y asistentes: AWS, Azure, Google Cloud, IBM Watson, asistentes de voz, modelos abiertos y modelos locales. Cómo se consumen por API y cómo se evalúan.</p><div class="sad-card-links"><a href="ud03-plataformas/ud03-teoria/">Teoría</a> · <a href="ud03-plataformas/ud03-practicas/">Prácticas</a> · <a href="ud03-plataformas/ud03-juego/">Juego</a></div></div>
  <div class="sad-card"><span class="sad-card-ra">RA2 · 20 h</span><h3>UD04 · Entornos de modelado visual</h3><p>Herramientas de modelado sin código o con poco código (KNIME, Orange, Azure Machine Learning designer, IBM SPSS Modeler): recolectar, manipular, modelar y evaluar con flujos de nodos.</p><div class="sad-card-links"><a href="ud04-modelado-visual/ud04-teoria/">Teoría</a> · <a href="ud04-modelado-visual/ud04-practicas/">Prácticas</a> · <a href="ud04-modelado-visual/ud04-juego/">Juego</a></div></div>
  <div class="sad-card"><span class="sad-card-ra">RA2 · 30 h</span><h3>UD05 · Modelado de redes neuronales con TensorFlow y Keras</h3><p>Modelado de redes con módulos predefinidos: Keras sobre TensorFlow, capas, compilación, entrenamiento con retrollamadas, modelos preentrenados y exportación a formatos portables.</p><div class="sad-card-links"><a href="ud05-redes-keras/ud05-teoria/">Teoría</a> · <a href="ud05-redes-keras/ud05-practicas/">Prácticas</a> · <a href="ud05-redes-keras/ud05-juego/">Juego</a></div></div>
  <div class="sad-card"><span class="sad-card-ra">RA2 · 30 h</span><h3>UD06 · Una aplicación de IA de principio a fin</h3><p>Del modelo a la aplicación: servicio web con FastAPI, interfaz web en JavaScript, contenedor Docker, pruebas, registro de predicciones, evaluación en uso y herramientas de generación de código.</p><div class="sad-card-links"><a href="ud06-aplicacion/ud06-teoria/">Teoría</a> · <a href="ud06-aplicacion/ud06-practicas/">Prácticas</a> · <a href="ud06-aplicacion/ud06-juego/">Juego</a></div></div>
  <div class="sad-card"><span class="sad-card-ra">RA3 · 30 h</span><h3>UD07 · Convergencia tecnológica</h3><p>Conexión entre voz, datos, sonido e imágenes; IoT, nube y blockchain como sistemas de convergencia; sus características, la seguridad y la mejora en la toma de decisiones de un negocio conectado.</p><div class="sad-card-links"><a href="ud07-convergencia/ud07-teoria/">Teoría</a> · <a href="ud07-convergencia/ud07-practicas/">Prácticas</a> · <a href="ud07-convergencia/ud07-juego/">Juego</a></div></div>
  <div class="sad-card"><span class="sad-card-ra">RA4 · 25 h</span><h3>UD08 · Automatización industrial y de negocio</h3><p>Estrategias corporativas y modelos de negocio actuales, la relación con los clientes, la gestión de activos y recursos, modelos de automatización (RPA, BPM, Industria 4.0, mantenimiento predictivo) y su conveniencia.</p><div class="sad-card-links"><a href="ud08-automatizacion/ud08-teoria/">Teoría</a> · <a href="ud08-automatizacion/ud08-practicas/">Prácticas</a> · <a href="ud08-automatizacion/ud08-juego/">Juego</a></div></div>
</div>

## Tu progreso

Cada unidad tiene un **juego** con tres retos: quiz, parejas y caza de errores. Complétalos para ganar su medalla y subir de nivel. Las marcas se guardan solo en este navegador.

{{< progreso >}}

## Relación entre unidades y resultados de aprendizaje

| Unidad | RA1 | RA2 | RA3 | RA4 | Horas |
|---|:-:|:-:|:-:|:-:|--:|
| UD01 · Programas y lenguajes para la IA | ● |  |  |  | 30 |
| UD02 · Lenguajes de marcado y formatos de datos | ● |  |  |  | 20 |
| UD03 · Plataformas y servicios de IA |  | ● |  |  | 25 |
| UD04 · Entornos de modelado visual |  | ● |  |  | 20 |
| UD05 · Modelado de redes neuronales con TensorFlow y Keras |  | ● |  |  | 30 |
| UD06 · Una aplicación de IA de principio a fin |  | ● |  |  | 30 |
| UD07 · Convergencia tecnológica |  |  | ● |  | 30 |
| UD08 · Automatización industrial y de negocio |  |  |  | ● | 25 |

## Los cursos de especialización

Este módulo cierra el curso de **Inteligencia artificial y big data**: convierte los modelos en aplicaciones y los sitúa en la empresa. Antes viste la IA que no aprende en [Modelos de inteligencia artificial](https://lorenalresusta.github.io/Modelos-IA/) y cómo se entrenan los modelos en [Sistemas de aprendizaje automático](https://lorenalresusta.github.io/Sistemas-AA/).

Hay **tres cursos de especialización** relacionados con la inteligencia artificial. Son títulos distintos, cada uno con su real decreto, y se pueden cursar por separado. Este sitio forma parte de una serie de apuntes que cubre **solo los módulos que imparte el profesorado de Informática**.

| Curso de especialización | Real decreto | Familia profesional | Horas | ¿Incluye este módulo? |
|---|---|---|--:|:-:|
| Aprendizaje automático: gestión de datos y entrenamiento | [RD 183/2026](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-5869) | Inteligencia Artificial y Data | 800 | No |
| Aprendizaje automático: instalación, despliegue y explotación de sistemas | [RD 184/2026](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-5870) | Inteligencia Artificial y Data | 540 | No |
| Inteligencia artificial y big data | [RD 279/2021](https://www.boe.es/buscar/act.php?id=BOE-A-2021-7686) | Informática y Comunicaciones | 600 | **Sí** |

Las horas son las del real decreto, con la formación en empresa incluida.

### Aprendizaje automático: gestión de datos y entrenamiento

[RD 183/2026](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-5869), 800 h en total.

| Código | Módulo | Horas | Apuntes |
|---|---|--:|---|
| 5144 | Inteligencia artificial y aprendizaje automático | 45 | [abrir](https://lorenalresusta.github.io/IA-Aprendizaje-Automatico/) |
| 5104 | Extracción, transformación y carga de datos desde fuentes múltiples | 115 | [abrir](https://lorenalresusta.github.io/ETL-Datos/) |
| 5109 | Depuración, limpieza y clasificación de datos | 75 | [abrir](https://lorenalresusta.github.io/Depuracion-Datos/) |
| 5134 | Diseño y evaluación de modelos basados en aprendizaje automático | 75 | [abrir](https://lorenalresusta.github.io/Modelos-AA/) |
| 5149 | Desarrollo de componentes software para sistemas de aprendizaje automático | 90 | [abrir](https://lorenalresusta.github.io/Componentes-AA/) |

### Aprendizaje automático: instalación, despliegue y explotación de sistemas

[RD 184/2026](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-5870), 540 h en total.

| Código | Módulo | Horas | Apuntes |
|---|---|--:|---|
| 5144 | Inteligencia artificial y aprendizaje automático | 45 | [abrir](https://lorenalresusta.github.io/IA-Aprendizaje-Automatico/) |
| 5170 | Instalación y mantenimiento de sistemas de aprendizaje automático | 65 | sin apuntes (Sistemas y Aplicaciones Informáticas) |
| 5171 | Despliegue de sistemas de aprendizaje automático | 70 | sin apuntes (Sistemas y Aplicaciones Informáticas) |
| 5172 | Explotación de servicios de procesamiento y analítica de datos | 90 | [abrir](https://lorenalresusta.github.io/Analitica-Datos/) |

### Inteligencia artificial y big data

[RD 279/2021](https://www.boe.es/buscar/act.php?id=BOE-A-2021-7686), 600 h en total (en la Comunitat Valenciana, el Decreto 95/2026 amplía los módulos a 90, 90, 210, 90 y 120 horas).

| Código | Módulo | Horas | Apuntes |
|---|---|--:|---|
| 5071 | Modelos de inteligencia artificial | 40 | [abrir](https://lorenalresusta.github.io/Modelos-IA/) |
| 5072 | Sistemas de aprendizaje automático | 50 | [abrir](https://lorenalresusta.github.io/Sistemas-AA/) |
| 5073 | Programación de inteligencia artificial | 110 | **estás aquí** |
| 5074 | Sistemas de big data | 55 | sin apuntes (Sistemas y Aplicaciones Informáticas) |
| 5075 | Big data aplicado | 75 | sin apuntes (Sistemas y Aplicaciones Informáticas) |

