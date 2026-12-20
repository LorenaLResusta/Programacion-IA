---
title: "UD02 · Prácticas"
weight: 2
bookToc: true
---

# UD02 · Prácticas

{{< ra "RA1:f" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [2.1 Leer el catálogo XML](#práctica-21--leer-el-catálogo-xml) | Guiada | ●●○ | 2,5 | RA1: f |
| [2.2 JSON y JSON Schema](#práctica-22--json-y-json-schema) | Guiada | ●●○ | 2,5 | RA1: f |
| [2.3 De HTML a datos](#práctica-23--de-html-a-datos) | Autónoma | ●●○ | 2 | RA1: f |
| [2.4 Configuraciones en YAML](#práctica-24--configuraciones-en-yaml) | Análisis | ●○○ | 1,5 | RA1: f |
| [2.5 La ficha del modelo](#práctica-25--la-ficha-del-modelo) | Autónoma | ●●○ | 1,5 | RA1: f |
| [Tarea del proyecto · Los formatos de BiciTuria](#tarea-del-proyecto--los-formatos-de-bicituria) | Proyecto | ●●○ | 2 | RA1: f |
| **Total** | | | **12 h** | |

---

## Práctica 2.1 · Leer el catálogo XML

{{< practica num="2.1" tipo="Guiada" duracion="2,5 h" nivel="2" ra="RA1: f" teo="2.3 2.4" entorno="Python · lxml · defusedxml" entrega="src/catalogo.py, esquemas/catalogo.xsd e informes/p2_1-xml.md" >}}

{{< teoria "2.1" >}}

#### Objetivo

Leer, consultar y validar un documento XML con espacios de nombres.

#### Desarrollo

{{% steps %}}

1. **Preparar.** Instala `lxml` y `defusedxml` con `uv add`. Abre `datos/catalogo.xml` en el editor y dibuja el árbol de una estación: raíz, elementos, atributos y el espacio de nombres `geo`.
2. **Leer.** Escribe `src/catalogo.py` con una función `leer_catalogo(ruta)` que use `defusedxml` y devuelva una lista de diccionarios con `id`, `nombre`, `barrio`, `capacidad`, `lat` y `lon` con los tipos correctos (enteros y decimales, no cadenas). Comprueba que salen 60 estaciones y 1365 anclajes.
3. **Comparar.** Compara tu lista con `datos/estaciones.csv`: ¿coinciden nombres, barrios y coordenadas? Anota qué información tiene uno de los formatos que no tenga el otro.
4. **XPath.** Con `lxml`, responde con una sola expresión XPath a cada pregunta: cuántas estaciones tienen 25 anclajes o más (29), cómo se llaman las de Ruzafa, cuál es la capacidad total y qué barrio tiene la estación con `id` 40. Para consultar `geo:lat` con XPath tendrás que pasar el diccionario de espacios de nombres.
5. **Esquema.** Descarga {{< descarga "recursos/geo.xsd" >}}, que define `lat` y `long` en su espacio de nombres, y escribe `esquemas/catalogo.xsd` para el catálogo: raíz con atributo `servicio`, estaciones con `id` entero positivo y único, `capacidad` entre 5 y 40, y los cuatro elementos hijos en orden.
6. **Validar.** Valida el catálogo con `etree.XMLSchema`. Después prepara tres copias estropeadas (una capacidad de 150, un `id` repetido y un `barrio` que falta) y comprueba que el esquema detecta cada error con su línea.

{{% /steps %}}

#### Lista de comprobación

- [ ] Árbol de una estación dibujado.
- [ ] Lectura segura con tipos correctos (60 estaciones, 1365 anclajes).
- [ ] Comparación con el CSV.
- [ ] Cuatro consultas XPath.
- [ ] Esquema XSD que valida el catálogo.
- [ ] Tres errores detectados con su línea.

---

## Práctica 2.2 · JSON y JSON Schema

{{< practica num="2.2" tipo="Guiada" duracion="2,5 h" nivel="2" ra="RA1: f" teo="2.5 2.8" entorno="Python · jsonschema" entrega="esquemas/ocupacion.schema.json, src/validar_ocupacion.py e informes/p2_2-json.md" >}}

{{< teoria "2.2" >}}

#### Objetivo

Describir con un esquema los mensajes de los sensores y separar los válidos de los erróneos.

#### Desarrollo

{{% steps %}}

1. **Datos con errores.** Genera un segundo juego de datos sin limpiar: `python3 bicituria.py --salida datos-sucios`. Mira las primeras líneas de `ocupacion.jsonl` y anota las claves, sus tipos y los valores que esperas en cada una.
2. **Esquema.** Escribe `esquemas/ocupacion.schema.json` (borrador 2020-12): las cinco claves obligatorias, tipos, mínimos y máximos, el formato de `ts` con un patrón y sin claves adicionales.
3. **Validar.** Escribe `src/validar_ocupacion.py`, que lea el fichero **línea a línea**, separe las líneas que no son JSON, valide las demás con `Draft202012Validator` y escriba dos ficheros: `ocupacion_ok.jsonl` y `cuarentena.jsonl`, con el motivo del error en cada línea de la cuarentena.
4. **Resumen.** Cuenta los errores por clave y tipo. Deberías encontrar 294 mensajes con `bicis` a `null` y 81 con bicis negativas. Comprueba que con los datos limpios no aparece ninguno.
5. **Más reglas.** Hay errores que el esquema no puede ver: mensajes duplicados (misma estación y hora) o que `bicis + anclajes` supere la capacidad de la estación. Añade esas dos comprobaciones en Python y cuéntalas.
6. **Informe.** Explica qué comprueba el esquema, qué comprueba tu código y por qué conviene separar las dos cosas.

{{% /steps %}}

#### Lista de comprobación

- [ ] Esquema con tipos, límites, patrón y claves obligatorias.
- [ ] Validación línea a línea con cuarentena y motivo.
- [ ] Recuento de errores por clave (294 nulos y 81 negativos).
- [ ] Duplicados y capacidad comprobados en código.
- [ ] Informe con la separación de responsabilidades.

---

## Práctica 2.3 · De HTML a datos

{{< practica num="2.3" tipo="Autónoma" duracion="2 h" nivel="2" ra="RA1: f" teo="2.2" entorno="Python · Beautiful Soup" entrega="src/estado_html.py, datos/estado.json e informes/p2_3-html.md" >}}

{{< teoria "2.3" >}}

#### Objetivo

Extraer datos estructurados de una página HTML semántica y valorar el HTML como fuente de datos.

#### Desarrollo

{{% steps %}}

1. **Analizar.** Descarga {{< descarga "recursos/estado.html" >}} y ábrelo en el navegador y en el editor. Señala las etiquetas semánticas (`header`, `nav`, `main`, `section`, `aside`, `time`, `caption`, `th scope`) y explica qué aporta cada una a una persona con lector de pantalla.
2. **Extraer.** Con Beautiful Soup, escribe `src/estado_html.py` que obtenga la fecha de actualización del atributo `datetime` y una lista con `id`, `nombre`, `barrio`, `bicis`, `libres` y `estado` de cada fila. Guarda el resultado en `datos/estado.json` con la fecha y la lista. Deberías obtener 12 estaciones y 99 bicis.
3. **Validar.** Escribe un JSON Schema para `estado.json` y valida tu salida con él.
4. **Fragilidad.** Cambia el orden de las columnas de la tabla en una copia de la página. ¿Sigue funcionando tu programa? Hazlo robusto leyendo las cabeceras de la tabla en lugar de usar posiciones fijas.
5. **Ética.** Busca el `robots.txt` de dos servicios públicos de bicicletas reales y explica qué permiten. Compara obtener los datos de su web con hacerlo de su API o de un portal de datos abiertos.

{{% /steps %}}

#### Lista de comprobación

- [ ] Etiquetas semánticas identificadas.
- [ ] Extracción de la fecha y las 12 filas.
- [ ] Salida validada con un esquema.
- [ ] Lectura por cabeceras, robusta al orden.
- [ ] Comparación entre web, API y datos abiertos.

---

## Práctica 2.4 · Configuraciones en YAML

{{< practica num="2.4" tipo="Análisis" duracion="1,5 h" nivel="1" ra="RA1: f" teo="2.6 2.8" entorno="Python · PyYAML" entrega="config/entrenamiento.yaml, src/config.py e informes/p2_4-yaml.md" >}}

{{< teoria "2.4" >}}

#### Objetivo

Escribir configuraciones YAML sin caer en sus trampas y cargarlas de forma segura.

#### Desarrollo

{{% steps %}}

1. **Trampas.** Carga con `yaml.safe_load` un fichero con estas líneas y anota qué tipo y valor obtienes en cada una: `paises: [es, fr, no]`, `activo: yes`, `version: 1.10`, `hora: 22:30`, `codigo: 012`. Corrige el fichero para que todas lleguen como texto.
2. **Configuración.** Escribe `config/entrenamiento.yaml` con el modelo, la ruta de los datos, las fechas, los parámetros y la lista de variables del predictor de demanda, con comentarios que expliquen cada bloque.
3. **Cargar y validar.** Escribe `src/config.py` con una función `cargar(ruta)` que use `safe_load` y valide el resultado con un JSON Schema (sí: un esquema JSON sirve también para datos que vienen de YAML).
4. **Seguridad.** Prueba a cargar `!!python/object/apply:os.system ['echo hola']` con `safe_load` y explica qué habría pasado con un cargador inseguro.
5. **Comparar.** Escribe la misma configuración en JSON y en TOML y valora los tres formatos para un fichero que editan personas.

{{% /steps %}}

#### Lista de comprobación

- [ ] Cinco trampas identificadas y corregidas.
- [ ] Configuración comentada.
- [ ] Carga segura y validación con esquema.
- [ ] Prueba del cargador seguro explicada.
- [ ] Comparación YAML, JSON y TOML.

---

## Práctica 2.5 · La ficha del modelo

{{< practica num="2.5" tipo="Autónoma" duracion="1,5 h" nivel="2" ra="RA1: f" teo="2.6 2.7" entorno="Markdown · YAML" entrega="modelos/FICHA.md" >}}

{{< teoria "2.5" >}}

#### Objetivo

Documentar un modelo con una ficha en Markdown y cabecera YAML.

#### Desarrollo

{{% steps %}}

1. **Ejemplos.** Lee las fichas de dos modelos públicos en Hugging Face y anota sus apartados.
2. **Cabecera.** Escribe la cabecera YAML de la ficha del predictor de demanda que exportaste a ONNX en la unidad 1: nombre, versión (entre comillas), tarea, datos, variables de entrada, métrica de validación y licencia.
3. **Cuerpo.** Escribe en Markdown los apartados de uso previsto, usos no previstos, datos de entrenamiento, evaluación, limitaciones y contacto, con una tabla de métricas.
4. **Leerla.** Escribe un pequeño programa que separe la cabecera del cuerpo, cargue la cabecera con `safe_load` y compruebe que tiene todos los campos obligatorios.

{{% /steps %}}

#### Lista de comprobación

- [ ] Apartados de dos fichas reales.
- [ ] Cabecera YAML completa y bien tipada.
- [ ] Cuerpo con limitaciones y tabla de métricas.
- [ ] Programa que comprueba la cabecera.

---

## Tarea del proyecto · Los formatos de BiciTuria

{{< practica etiqueta="Proyecto" num="UD02" tipo="Proyecto" duracion="2 h" nivel="2" ra="RA1: f" teo="2.1 2.7" entorno="XML · JSON · YAML · Markdown" entrega="esquemas/" >}}

{{< teoria "2.P" >}}

#### Objetivo

Reunir los contratos de datos de BiciTuria en una carpeta de esquemas.

#### Desarrollo

{{% steps %}}

1. **Inventario.** Haz una tabla con cada dato que entra o sale de BiciTuria (catálogo, sensores, tiempo, viajes, configuración, predicción de la API, ficha del modelo), su formato y quién lo escribe y quién lo lee.
2. **Esquemas.** Reúne en `esquemas/` el XSD del catálogo, los JSON Schema de los sensores y de la configuración, y añade uno para `tiempo.json` y otro para la respuesta de la API de predicción.
3. **Ficha.** Copia la ficha del modelo y comprueba que su cabecera pasa tu validación.
4. **Prueba.** Escribe un `validar_todo.py` que valide cada fichero de datos con su esquema e imprima un resumen.

{{% /steps %}}

#### Lista de comprobación

- [ ] Inventario de formatos.
- [ ] Cinco esquemas en la carpeta.
- [ ] Ficha del modelo validada.
- [ ] Validación de todo en un solo programa.
