---
title: "Proyecto BiciTuria"
weight: 5
bookToc: true
---

# Proyecto transversal: BiciTuria

## Qué es BiciTuria

**BiciTuria** es un servicio **ficticio** de bicicleta compartida de una ciudad mediterránea: 60 estaciones repartidas por 12 barrios, unas 700 bicis, 6 000 personas abonadas y unos 90 000 viajes al año. Todo lo que verás de BiciTuria es inventado, pero se comporta como un servicio real: hay más viajes en hora punta que de madrugada, menos cuando llueve y casi ninguno a mediodía en agosto; las estaciones del centro se vacían por la mañana y se llenan por la tarde; y la gente escribe las quejas como escribe la gente, con mayúsculas, faltas y emojis.

Las cinco preguntas que BiciTuria quiere responder con aprendizaje automático, y que recorren todos los módulos del curso:

| Pregunta | Tipo de problema | Dónde se trabaja |
|---|---|---|
| ¿Cuántas bicis se van a pedir mañana en cada estación? | regresión, serie temporal | Modelos (5134) y Analítica (5172) |
| ¿Se quedará vacía esta estación en la próxima hora? | clasificación | Modelos (5134) y Componentes (5149) |
| ¿De qué tipo es esta avería, a partir del texto del aviso? | clasificación de texto | Componentes (5149) y Analítica (5172) |
| ¿Qué grupos de personas usan el servicio de forma parecida? | agrupamiento (*clustering*) | Depuración (5109) y Componentes (5149) |
| ¿Puede un asistente resolver las dudas más frecuentes? | asistente conversacional | Analítica (5172) |

Antes de responder a nada hay que **reunir** los datos (están en sitios distintos y en formatos distintos), **limpiarlos** (vienen con errores) y **comprobar que no discriminan** a nadie. Por eso el curso empieza por los datos y termina por los modelos y los servicios.

## Los datos

Los datos se generan con un programa en Python que solo usa la biblioteca estándar, así que no tienes que descargar nada pesado: lo ejecutas y en dos segundos tienes un año entero.

{{< descarga "recursos/bicituria/bicituria.py" >}}

```bash
python3 bicituria.py                    # carpeta datos/ con un año de datos
python3 bicituria.py --limpio           # los mismos datos sin errores introducidos
python3 bicituria.py --viajes 2000000 --salida grande/   # para las prácticas de datos masivos
```

| Fichero | Formato | Contenido |
|---|---|---|
| `estaciones.csv` | CSV | estación, nombre, barrio, coordenadas, capacidad y fecha de alta |
| `catalogo.xml` | XML | las mismas estaciones, como las publica el ayuntamiento (ficticio) |
| `usuarios.csv` | CSV | persona abonada: alta, año de nacimiento, género, tipo de abono y código postal |
| `viajes.csv` | CSV | cada viaje: persona, bici, estación de origen y destino, inicio, fin, minutos y kilómetros |
| `tiempo.json` | JSON | temperatura, lluvia y viento hora a hora durante el año |
| `ocupacion.jsonl` | JSON Lines | lectura horaria de los sensores de 10 estaciones: bicis y anclajes libres |
| `incidencias.csv` | CSV | avisos de avería con el texto que escribió quien la vio y, a veces, su categoría |

> [!WARNING]
> Los datos **traen errores a propósito**: viajes duplicados, duraciones negativas, fechas en dos formatos, estaciones que no existen, años de nacimiento imposibles, géneros escritos de muchas maneras, códigos postales mal escritos (`46010.0`, con espacios o con un dígito menos), lecturas de sensores repetidas o vacías y textos en mayúsculas o con la codificación rota. Encontrarlos y decidir qué hacer con ellos es parte del trabajo. Si quieres concentrarte en otra cosa, genera los datos con `--limpio`.

Con la misma semilla (`--semilla 2026`, la de por defecto) todo el grupo tiene exactamente los mismos datos, así que los resultados se pueden comparar. Cambia la semilla para comprobar que tu solución no depende de la suerte.

## Cómo está organizado el trabajo

Cada unidad termina con una **tarea del proyecto** que añade una pieza a BiciTuria. Guarda todo en un único repositorio Git propio con esta estructura, que se mantiene en todos los módulos del curso:

```text
bicituria/
├── datos/            ← lo que genera bicituria.py (no se sube: está en .gitignore)
├── cuadernos/        ← Jupyter: exploración y experimentos (ud01-..., ud02-...)
├── src/bicituria/    ← código reutilizable (paquete de Python)
├── tests/            ← pruebas con pytest
├── informes/         ← informes en Markdown o PDF con sus gráficas
├── pyproject.toml    ← dependencias (uv)
└── README.md         ← cómo se instala y se ejecuta, y uso declarado de asistentes de IA
```

## Las tareas de este módulo

En este módulo conviertes los modelos de BiciTuria en una aplicación que se puede usar, la conectas con los sensores de las estaciones y evalúas cómo cambia el negocio.

| Unidad | Tarea | Qué queda en el repositorio |
|---|---|---|
| UD01 | [El lenguaje de cada pieza](/ud01-lenguajes/ud01-practicas/#tarea-del-proyecto--el-lenguaje-de-cada-pieza) | `informes/lenguajes.md`: qué lenguaje usar en cada parte de BiciTuria y por qué |
| UD02 | [Los formatos de BiciTuria](/ud02-marcado/ud02-practicas/#tarea-del-proyecto--los-formatos-de-bicituria) | `esquemas/`: esquemas JSON y XSD y la ficha del modelo en Markdown y YAML |
| UD03 | [La plataforma para BiciTuria](/ud03-plataformas/ud03-practicas/#tarea-del-proyecto--la-plataforma-para-bicituria) | `informes/plataforma.md`: comparación y recomendación de plataforma de IA |
| UD04 | [El flujo visual de la demanda](/ud04-modelado-visual/ud04-practicas/#tarea-del-proyecto--el-flujo-visual-de-la-demanda) | `flujos/`: el flujo de KNIME exportado y su comparación con el código |
| UD05 | [La red de la demanda en Keras](/ud05-redes-keras/ud05-practicas/#tarea-del-proyecto--la-red-de-la-demanda-en-keras) | `modelos/`: la red guardada, exportada y su ficha |
| UD06 | [La aplicación de previsión](/ud06-aplicacion/ud06-practicas/#tarea-del-proyecto--la-aplicación-de-previsión) | `servicios/prevision/`: API, página web, pruebas y contenedor |
| UD07 | [La estación conectada](/ud07-convergencia/ud07-practicas/#tarea-del-proyecto--la-estación-conectada) | `servicios/iot/`: sensores MQTT, registro y cuadro de mando |
| UD08 | [El plan de automatización](/ud08-automatizacion/ud08-practicas/#tarea-del-proyecto--el-plan-de-automatización) | `informes/automatizacion.md`: procesos, modelo elegido y retorno de la inversión |

## Los cursos de especialización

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

