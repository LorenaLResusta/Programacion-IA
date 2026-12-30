---
title: "UD02 · Teoría"
weight: 1
bookToc: true
---

# UD02 · Lenguajes de marcado y formatos de datos

## Resumen del tema

Los datos de BiciTuria no llegan en un único formato. El catálogo de estaciones es un fichero XML, los sensores mandan una línea JSON cada hora, la web publica el estado en HTML, la configuración del entrenamiento está en YAML y la documentación del modelo, en Markdown. Un programa de IA pasa buena parte de su vida **leyendo y escribiendo formatos**, y un error al leerlos (un campo que falta, un número que llega como texto, un `no` que se convierte en `False`) estropea el modelo sin avisar. En esta unidad valoras los **lenguajes de marcado** y los formatos de datos más usados en IA, aprendes a **validarlos con esquemas** y a leerlos de forma segura.

{{< ra "RA1:f" >}}

> [!TIP]
> **Desde cero.** Marcar un texto es añadirle etiquetas que dicen qué es cada parte, como cuando subrayas en amarillo los nombres y en verde las fechas. El ordenador no entiende el texto, pero sí las marcas: con ellas sabe que «Ruzafa» es un barrio y que «15» es la capacidad de una estación.

### Objetivos de aprendizaje

- Explicar qué es un lenguaje de marcado y en qué se diferencia de un lenguaje de programación.
- Leer y escribir documentos HTML, XML, JSON, YAML y Markdown.
- Validar documentos con esquemas XSD y JSON Schema.
- Elegir el formato adecuado para cada uso en un sistema de IA.
- Leer formatos de origen externo sin abrir agujeros de seguridad.

---

## 1. Qué es un lenguaje de marcado

Un **{{< g "marcado" "lenguaje de marcado" >}}** describe la **estructura y el significado** de un contenido con etiquetas o reglas de sintaxis. No tiene variables, bucles ni condiciones: no **hace** nada, solo **describe**. Por eso no es un lenguaje de programación, aunque los programas lo lean y lo generen constantemente.

| Formato | Para qué se usa | En BiciTuria |
|---|---|---|
| HTML | Páginas web que lee una persona | La página con el estado de las estaciones |
| XML | Intercambio de documentos con estructura estricta | El catálogo de estaciones del ayuntamiento |
| JSON | Intercambio de datos entre programas y APIs | Los mensajes de los sensores, la API de predicción |
| YAML | Configuración que escriben personas | Los parámetros del entrenamiento |
| Markdown | Documentación sencilla | La ficha del modelo, los informes |
| CSV | Tablas planas | Viajes y usuarios |

CSV no es un lenguaje de marcado (no tiene etiquetas ni anidamiento), pero aparece en todos los proyectos de datos y conviene compararlo con los demás. Tres preguntas ayudan a elegir: **¿quién lo escribe?** (una persona o un programa), **¿qué forma tienen los datos?** (tabla, árbol, documento) y **¿hace falta validarlo con rigor?**

{{< practicas "2.1" >}}

## 2. HTML semántico

HTML marca el contenido de una página web. El **HTML semántico** usa cada etiqueta por su significado, no por su aspecto: `<nav>` para la navegación, `<main>` para el contenido principal, `<table>` para datos tabulares, `<time datetime="…">` para fechas.

```html
<section id="estado">
  <h2>Estado de las estaciones</h2>
  <p>Actualizado: <time datetime="2026-12-19T08:00">19 de diciembre, 8:00</time></p>
  <table>
    <caption>Bicis y anclajes libres por estación</caption>
    <thead><tr><th scope="col">Estación</th><th scope="col">Bicis</th></tr></thead>
    <tbody>
      <tr data-id="1"><th scope="row">Calle de las Flores</th><td>10</td></tr>
    </tbody>
  </table>
</section>
```

El HTML semántico mejora la **accesibilidad** (un lector de pantalla anuncia la tabla, sus columnas y su título) y facilita que un programa **extraiga datos**: el atributo `datetime` da la fecha en un formato que se procesa sin ambigüedad, y `data-id` lleva el identificador sin mostrarlo. Con la biblioteca **Beautiful Soup** se recorren las filas con selectores CSS:

```python
from bs4 import BeautifulSoup

pagina = BeautifulSoup(open("estado.html", encoding="utf-8"), "html.parser")
for fila in pagina.select("#estado tbody tr"):
    celdas = [c.get_text(strip=True) for c in fila.find_all(["th", "td"])]
    print(int(fila["data-id"]), celdas)
```

Extraer datos de páginas ajenas (**web scraping**) tiene límites: respeta las condiciones de uso y el fichero `robots.txt` del sitio, no lo satures de peticiones y, si existe una API, úsala. Una página puede cambiar su diseño mañana; una API documentada, no.

{{< ilustra id="ud02-semantico" alt="Página dividida en zonas con nombre: header arriba, nav para el menú, main con el contenido y dentro article, aside al lado y footer abajo." pie="Cada etiqueta dice para qué sirve su zona, no cómo se ve." >}}

{{< practicas "2.2" >}}

## 3. XML: elementos, atributos y espacios de nombres

Un documento **{{< g "xml" "XML" >}}** es un **árbol** de elementos. Este es el principio del catálogo de estaciones:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<catalogo servicio="BiciTuria" xmlns:geo="http://www.w3.org/2003/01/geo/wgs84_pos#">
  <estacion id="1" capacidad="15">
    <nombre>Calle de las Flores</nombre>
    <barrio>Ciutat Vella</barrio>
    <geo:lat>39.46991</geo:lat>
    <geo:long>-0.376276</geo:long>
  </estacion>
</catalogo>
```

- La **declaración** (`<?xml …?>`) indica la versión y la codificación.
- Hay un único **elemento raíz** (`catalogo`) que contiene a los demás.
- Los **elementos** tienen etiqueta de apertura y de cierre, y se anidan sin cruzarse.
- Los **atributos** (`id`, `capacidad`) añaden datos simples a un elemento. Como regla: atributos para identificadores y metadatos, elementos para el contenido.
- Un documento que cumple estas reglas está **bien formado**. Si además cumple un esquema, es **válido**.

Los **espacios de nombres** evitan choques de nombres cuando se mezclan vocabularios. `lat` y `long` no son inventos de BiciTuria: vienen de un vocabulario geográfico del W3C, identificado por una URI y abreviado con el prefijo `geo`. La URI es solo un **nombre único**; no hace falta que se pueda abrir.

Al leer XML con Python hay que indicar el espacio de nombres:

```python
import defusedxml.ElementTree as ET            # versión segura, ver el apartado 8

NS = {"geo": "http://www.w3.org/2003/01/geo/wgs84_pos#"}
raiz = ET.parse("datos/catalogo.xml").getroot()
for e in raiz.findall("estacion"):
    print(e.get("id"), e.findtext("nombre"), float(e.findtext("geo:lat", namespaces=NS)))
```

El catálogo tiene 60 estaciones en 12 barrios, con 1365 anclajes en total. Todo lo que hay dentro de un XML es **texto**: `capacidad="15"` llega como la cadena `"15"` y hay que convertirla.

{{< practicas "2.3" >}}

## 4. XPath y esquemas XSD

**XPath** es un lenguaje para seleccionar partes de un árbol XML con rutas, como las rutas de un sistema de ficheros:

| Expresión | Qué selecciona | Resultado en el catálogo |
|---|---|---|
| `//estacion` | Todas las estaciones | 60 elementos |
| `//estacion[@capacidad>=25]` | Estaciones con 25 anclajes o más | 29 |
| `//estacion[barrio='Ruzafa']/nombre/text()` | Nombres de las estaciones de Ruzafa | 5 nombres |
| `sum(//estacion/@capacidad)` | Suma de capacidades | 1365 |

```python
from lxml import etree

arbol = etree.parse("datos/catalogo.xml")
print(arbol.xpath("count(//estacion[@capacidad>=25])"))     # 29.0
```

Un **esquema XSD** (XML Schema Definition) describe qué estructura debe tener un documento: qué elementos, en qué orden, de qué tipo, con qué límites. Es un contrato entre quien produce el XML y quien lo consume.

```xml
<xs:attribute name="capacidad" use="required">
  <xs:simpleType>
    <xs:restriction base="xs:integer">
      <xs:minInclusive value="5"/>
      <xs:maxInclusive value="40"/>
    </xs:restriction>
  </xs:simpleType>
</xs:attribute>
```

Con un esquema completo, un catálogo con una capacidad de 150 o con dos estaciones con el mismo `id` se rechaza antes de llegar al modelo, con el número de línea del error:

```text
3  Element 'estacion', attribute 'capacidad': The value '150' is greater than the maximum value allowed ('40').
15 Element 'estacion': Duplicate key-sequence ['2'] in unique identity-constraint 'idUnico'.
```

{{< practicas "2.4" >}}

## 5. JSON y JSON Schema

**{{< g "json" "JSON" >}}** (JavaScript Object Notation) representa datos con **objetos** (`{"clave": valor}`), **listas** (`[…]`), cadenas, números, `true`, `false` y `null`. Es el formato natural de las APIs web y lo leen todos los lenguajes sin bibliotecas externas. Un mensaje de un sensor de estación:

```json
{"estacion": 1, "ts": "2026-01-01T00:00:00", "bicis": 7, "anclajes": 8, "bateria_sensor": 99.5}
```

A diferencia del XML, JSON **sí distingue tipos**: `7` es un número y `"7"` es una cadena. Pero no tiene fechas (se escriben como texto, mejor en formato ISO 8601), no admite comentarios y no exige nada sobre qué claves debe haber.

Para eso está **{{< g "json_schema" "JSON Schema" >}}**, un vocabulario (escrito en JSON) que describe cómo debe ser un documento:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "required": ["estacion", "ts", "bicis", "anclajes", "bateria_sensor"],
  "properties": {
    "estacion": {"type": "integer", "minimum": 1},
    "ts": {"type": "string", "pattern": "^\\d{4}-\\d\\d-\\d\\dT\\d\\d:\\d\\d:\\d\\d$"},
    "bicis": {"type": "integer", "minimum": 0},
    "anclajes": {"type": "integer", "minimum": 0},
    "bateria_sensor": {"type": "number", "minimum": 0, "maximum": 100}
  },
  "additionalProperties": false
}
```

Con el paquete `jsonschema` se validan los 87 743 mensajes de un año de sensores (los datos generados sin `--limpio`) en unos segundos: aparecen **294 mensajes con `bicis` a `null`** y **81 con bicis negativas**. Sin validar, esos valores habrían llegado al entrenamiento como ceros o como errores silenciosos.

JSON Schema se usa también para **documentar APIs** (OpenAPI lo incorpora), para validar formularios y para pedir a un modelo de lenguaje que responda con una estructura concreta (**salidas estructuradas**).

{{< practicas "2.5" >}}

## 6. YAML y Markdown

**{{< g "yaml" "YAML" >}}** está pensado para que lo escriban personas: usa la **sangría** en lugar de llaves y admite comentarios. Es el formato de configuración de Docker Compose, Kubernetes, GitHub Actions y muchas herramientas de IA.

```yaml
# entrenamiento.yaml
modelo: hgb
datos:
  ruta: datos/viajes.csv
  desde: 2026-01-01
parametros:
  max_iter: 300
  learning_rate: 0.05
variables: [hora, finde, mes, temp, lluvia_mm]
```

Su comodidad tiene trampas: YAML **adivina los tipos**, y a veces se equivoca. Con `yaml.safe_load` de PyYAML (que sigue la versión 1.1 de YAML):

| Escribes | Esperas | Obtienes |
|---|---|---|
| `paises: [es, fr, no]` | `"no"` (Noruega) | `False` |
| `activo: yes` | `"yes"` | `True` |
| `version: 1.10` | `"1.10"` | `1.1` |
| `hora: 22:30` | `"22:30"` | `1350` (base 60) |
| `codigo: 012` | `"012"` | `10` (octal) |

La solución es sencilla: **entrecomilla** los valores que deban ser texto y **valida** la configuración después de cargarla, igual que cualquier otro dato.

**Markdown** marca documentos con una sintaxis mínima: `#` para títulos, `**negrita**`, listas con guiones, tablas con barras y bloques de código entre tres acentos graves. Lo usan los README, las wikis, los cuadernos Jupyter y estos mismos apuntes. Muchos ficheros Markdown empiezan con una cabecera YAML (**front matter**) entre dos líneas `---`, que añade datos estructurados a un documento libre.

> [!TIP]
> **Pon comillas ante la duda.** En YAML, `no`, `3.10` y `08:30` pueden acabar siendo otra cosa. Entre comillas, son texto.

{{< practicas "2.6" >}}

## 7. Formatos del trabajo con IA

Además de los formatos generales, el trabajo con IA usa algunos propios:

- **JSONL** (JSON Lines): un objeto JSON por línea. Se puede leer y escribir **línea a línea** sin cargar todo el fichero, y si una línea se estropea, las demás siguen sirviendo. Es el formato de los registros de los sensores, de los conjuntos de ejemplos para ajustar modelos de lenguaje y de muchos registros (logs).
- **Ficheros de configuración** (YAML, JSON, TOML): guardan los parámetros de un experimento para poder repetirlo. Un experimento sin su configuración no es reproducible.
- **Fichas de modelo** (*model cards*): un documento, normalmente Markdown con cabecera YAML, que explica qué hace un modelo, con qué datos se entrenó, cómo se evaluó, sus limitaciones y su uso previsto. Hugging Face las usa en todos sus repositorios y el Reglamento de IA pide documentación técnica parecida para los sistemas de alto riesgo.
- **Formatos de modelos**: ficheros binarios como {{< g "onnx" "ONNX" >}}, SafeTensors o el formato de Keras, que guardan la estructura y los pesos. No son marcado, pero suelen ir acompañados de un JSON o un YAML con sus metadatos.
- **Formatos columnares** como Parquet: binarios, con tipos y comprimidos; mucho más rápidos que CSV para tablas grandes.

```yaml
---
nombre: demanda-bicituria
version: "1.2"
tarea: regresión
datos: viajes de 2026 agregados por hora
metricas: {mae_validacion: 2.95}
---
# Predictor de demanda de BiciTuria

{{< practicas "2.7" >}}

## Uso previsto
Estimar los viajes de la próxima hora para planificar el reparto de bicis.
## Limitaciones
No se entrenó con datos de agosto de varios años: en verano el error es mayor.
```

{{< animacion titulo="Un mensaje, de fuera adentro" alto="260" >}}
nodos:
  - {id: s, x: 80, y: 120, t: "Sensor", forma: pc, w: 90, h: 60, c: 1}
  - {id: p, x: 240, y: 120, t: "Parsear", forma: caja, w: 110, h: 46, c: 1}
  - {id: v, x: 405, y: 120, t: "Validar con el esquema", forma: caja, w: 175, h: 46, c: 2}
  - {id: ok, x: 580, y: 60, t: "Datos limpios", forma: cilindro, w: 120, h: 60, c: 2}
  - {id: ko, x: 580, y: 185, t: "Cuarentena", forma: cilindro, w: 120, h: 60, c: 3}
  - {id: m, x: 330, y: 240, t: "", forma: texto, w: 600, h: 20}
flechas:
  - {id: f1, de: s, a: p}
  - {id: f2, de: p, a: v}
  - {id: f3, de: v, a: ok}
  - {id: f4, de: v, a: ko}
pasos:
  - texto: "El sensor manda una línea de texto JSON. Para el programa todavía es solo una **cadena**."
    mostrar: [s, m]
    cambiar: {m: "Llega texto, no datos"}
  - texto: "Se **parsea** con un lector seguro: el texto se convierte en un objeto. Si la línea está rota, se descarta aquí."
    mostrar: [p, f1]
    resaltar: [p]
    cambiar: {m: "Del texto al objeto"}
  - texto: "Se **valida** contra el JSON Schema: claves obligatorias, tipos y límites."
    mostrar: [v, f2]
    resaltar: [v]
    cambiar: {m: "¿Cumple el contrato?"}
  - texto: "Los mensajes válidos pasan a los datos de entrenamiento; los demás van a una **cuarentena** con el motivo del error, para revisarlos sin perderlos."
    mostrar: [ok, ko, f3, f4]
    viaje: [{de: v, a: ok, t: "✓", c: 2}, {de: v, a: ko, t: "✗", c: 3}]
    cambiar: {m: "Nada entra en el modelo sin validar"}
{{< /animacion >}}

{{< ilustra id="ud02-jsonl" alt="Un fichero JSON con una lista hay que leerlo entero para entenderlo. En JSON Lines cada línea es un objeto completo: se puede leer de una en una y añadir al final." pie="En JSON Lines cada línea vale por sí sola." >}}

## 8. Seguridad al leer formatos

Un fichero que llega de fuera (un sensor, un cliente, una página web) es una **entrada no confiable**. Leerlo mal puede ser peligroso:

| Riesgo | Qué pasa | Defensa |
|---|---|---|
| Expansión de entidades XML («bomba de mil millones de risas») | Unas pocas líneas de entidades anidadas se expanden a gigabytes y agotan la memoria. Con tres niveles, 160 bytes ya producen 1000 caracteres; con diez niveles, miles de millones | `defusedxml`, que rechaza las entidades (`EntitiesForbidden`) |
| Entidades externas (XXE) | El XML pide incluir un fichero local, como `/etc/passwd`, o una URL interna | `defusedxml`; desactivar la resolución de entidades |
| YAML con objetos | `yaml.load` sin cargador seguro puede crear objetos de Python y ejecutar código (`!!python/object/apply:os.system`) | Usar siempre `yaml.safe_load` (lanza `ConstructorError`) |
| Deserializar `pickle` | Abrir un `.pkl` ajeno ejecuta el código que contenga | No abrir pickles de origen desconocido; usar ONNX, SafeTensors o JSON |
| HTML con código | Mostrar texto recibido como HTML permite inyectar *scripts* (XSS) | Escapar el texto o insertarlo con `textContent` |
| Datos inválidos | Tipos y valores inesperados rompen el modelo o el programa | Validar con esquemas y poner límites de tamaño |

La regla general: **parsear con lectores seguros, validar con un esquema, limitar el tamaño** y no ejecutar nunca nada que venga dentro de un fichero de datos.

{{< practicas "2.8" >}}

## Autoevaluación

{{< quiz >}}
- q: "¿Por qué un lenguaje de marcado no es un lenguaje de programación?"
  options: ["Porque no tiene etiquetas", "Porque describe la estructura del contenido pero no tiene variables, bucles ni condiciones", "Porque solo se usa en la web", "Porque no lo leen los programas"]
  answer: 1
  explain: "Describe, no ejecuta."
- q: "¿Para qué sirve el prefijo geo en <geo:lat>?"
  options: ["Para comprimir el XML", "Para indicar que lat pertenece a un vocabulario identificado por una URI y evitar choques de nombres", "Para abrir una página web", "Para que el valor sea un número"]
  answer: 1
  explain: "Es un espacio de nombres; la URI es solo un identificador."
- q: "Una configuración YAML tiene paises: [es, fr, no]. ¿Qué obtiene yaml.safe_load en el tercer elemento?"
  options: ["\"no\"", "False", "None", "Un error"]
  answer: 1
  explain: "YAML 1.1 interpreta no como booleano. Hay que entrecomillarlo."
- q: "¿Qué diferencia hay entre un XML bien formado y uno válido?"
  options: ["Ninguna", "El bien formado cumple la sintaxis; el válido cumple además un esquema", "El válido no tiene atributos", "El bien formado está comprimido"]
  answer: 1
  explain: "Válido = bien formado + conforme al XSD."
- q: "¿Por qué los registros de los sensores se guardan en JSONL y no en un único JSON?"
  options: ["Porque ocupa menos", "Porque se puede leer y añadir línea a línea, y una línea rota no inutiliza el resto", "Porque admite comentarios", "Porque es binario"]
  answer: 1
  explain: "Un objeto por línea."
- q: "¿Qué lector usarías para un XML que sube un cliente?"
  options: ["xml.etree sin más", "defusedxml", "eval", "pickle"]
  answer: 1
  explain: "Rechaza entidades y evita la expansión y el XXE."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud02-marcado/ud02-juego/): quiz, parejas y caza de errores.
