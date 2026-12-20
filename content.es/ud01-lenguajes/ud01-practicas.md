---
title: "UD01 · Prácticas"
weight: 2
bookToc: true
---

# UD01 · Prácticas

{{< ra "RA1:a,b,c,d,e" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [1.1 Anatomía de un programa](#práctica-11--anatomía-de-un-programa) | Guiada | ●○○ | 2 | RA1: a |
| [1.2 La misma tarea en cuatro lenguajes](#práctica-12--la-misma-tarea-en-cuatro-lenguajes) | Guiada | ●●○ | 3 | RA1: b, d |
| [1.3 Un modelo en Python y en R](#práctica-13--un-modelo-en-python-y-en-r) | Guiada | ●●○ | 3 | RA1: d |
| [1.4 IA en Java](#práctica-14--ia-en-java) | Guiada | ●●● | 3 | RA1: d, e |
| [1.5 IA con JavaScript, en Node.js y en el navegador](#práctica-15--ia-con-javascript-en-nodejs-y-en-el-navegador) | Guiada | ●●● | 3 | RA1: d, e |
| [1.6 Elegir el lenguaje](#práctica-16--elegir-el-lenguaje) | Análisis | ●●○ | 2 | RA1: c, e |
| [Tarea del proyecto · El lenguaje de cada pieza](#tarea-del-proyecto--el-lenguaje-de-cada-pieza) | Proyecto | ●●○ | 2 | RA1: a, b, c, d, e |
| **Total** | | | **18 h** | |

---

## Práctica 1.1 · Anatomía de un programa

{{< practica num="1.1" tipo="Guiada" duracion="2 h" nivel="1" ra="RA1: a" teo="1.1" entorno="Python · terminal" entrega="src/contar.py e informes/p1_1-anatomia.md" >}}

{{< teoria "1.1" >}}

#### Objetivo

Identificar la estructura de un programa informático y las etapas de su desarrollo.

#### Desarrollo

{{% steps %}}

1. **Datos.** Genera los datos con `python3 bicituria.py --limpio` y descarga {{< descarga "recursos/contar.py" >}}. Ejecútalo y comprueba que la hora con más viajes son las 8.
2. **Partes.** Señala en el código las importaciones, la entrada, el proceso, la salida y el control. ¿Qué falta? (pista: errores).
3. **Funciones.** Reorganízalo en tres funciones: `leer(ruta)`, `contar_por_hora(filas)` y `mostrar(conteo)`, más un bloque `if __name__ == "__main__":`.
4. **Errores.** Haz que el programa avise con un mensaje claro si el fichero no existe o si una fila tiene la fecha mal escrita, en lugar de terminar con una traza.
5. **Argumentos.** Permite elegir el fichero y el campo de agrupación desde la terminal con `argparse` (`--por hora` o `--por dia`).
6. **Etapas.** Escribe en el informe las etapas que has seguido (análisis, diseño, codificación, pruebas) y qué harías en el despliegue y el mantenimiento.

{{% /steps %}}

#### Lista de comprobación

- [ ] Programa ejecutado y comprobado.
- [ ] Partes del programa señaladas.
- [ ] Código organizado en funciones.
- [ ] Errores tratados con mensajes claros.
- [ ] Argumentos de terminal.
- [ ] Etapas descritas.

---

## Práctica 1.2 · La misma tarea en cuatro lenguajes

{{< practica num="1.2" tipo="Guiada" duracion="3 h" nivel="2" ra="RA1: b, d" teo="1.2 1.3 1.8" entorno="Python · Node.js · Java · R" entrega="src/lenguajes/ e informes/p1_2-cuatro-lenguajes.md" >}}

{{< teoria "1.2" >}}

#### Objetivo

Valorar las características de cuatro lenguajes resolviendo la misma tarea en cada uno.

#### Desarrollo

{{% steps %}}

1. **Ejecutar.** Descarga las cuatro versiones: {{< descarga "recursos/contar.py" >}}, {{< descarga "recursos/contar.mjs" >}}, {{< descarga "recursos/Contar.java" >}} y {{< descarga "recursos/contar.R" >}}. Ejecútalas (`node contar.mjs`, `javac Contar.java && java Contar`, `Rscript contar.R`) y comprueba que dan el mismo resultado.
2. **Comparar el código.** Haz una tabla con líneas de código, cómo se lee el fichero, cómo se declaran los tipos y cómo se trata la cabecera en cada lenguaje.
3. **Ampliar.** Añade a las cuatro versiones el cálculo de los kilómetros medios por hora. ¿En cuál ha sido más fácil? ¿En cuál has cometido más errores y cuándo los has detectado (al compilar o al ejecutar)?
4. **Medir.** Mide el tiempo de cada versión cinco veces y anota la mediana. Después genera diez veces más viajes (`--viajes 900000`) y repite. ¿Cambia el orden?
5. **Arranque.** Mide cuánto tarda cada lenguaje en ejecutar un programa vacío. ¿Qué parte del tiempo anterior era arranque?
6. **Valoración.** Escribe qué característica de cada lenguaje (tipado, ecosistema, rendimiento, facilidad) te ha parecido más relevante para esta tarea.

{{% /steps %}}

#### Lista de comprobación

- [ ] Cuatro versiones ejecutadas con el mismo resultado.
- [ ] Tabla comparativa del código.
- [ ] Kilómetros medios en los cuatro lenguajes.
- [ ] Tiempos con dos tamaños de datos.
- [ ] Tiempo de arranque medido.
- [ ] Valoración de las características.

---

## Práctica 1.3 · Un modelo en Python y en R

{{< practica num="1.3" tipo="Guiada" duracion="3 h" nivel="2" ra="RA1: d" teo="1.4 1.5" entorno="Python · R" entrega="src/modelo-py-r/ e informes/p1_3-python-r.md" >}}

{{< teoria "1.3" >}}

#### Objetivo

Valorar Python y R para el desarrollo de IA ajustando el mismo modelo en los dos lenguajes.

#### Desarrollo

{{% steps %}}

1. **R.** Ejecuta {{< descarga "recursos/modelo.R" >}} y comprueba el R² de 0,678. Muestra el resumen completo del modelo con `summary(m)` e interpreta los coeficientes y sus p-valores.
2. **Python.** Reproduce el mismo modelo con pandas y `LinearRegression` de scikit-learn, codificando la hora con variables binarias. Comprueba que los coeficientes coinciden.
3. **Estadística.** Repite el ajuste en Python con `statsmodels.formula.api.ols("viajes ~ C(h) + finde", d)`. ¿Qué te ofrece que no da scikit-learn?
4. **Un paso más.** En Python, entrena además un bosque aleatorio con las mismas variables y compara el R². En R, busca qué paquete usarías para lo mismo.
5. **Gráficos.** Dibuja los viajes medios por hora en los dos lenguajes (`ggplot2` o `plot` en R y matplotlib en Python).
6. **Valoración.** Compara los dos lenguajes en bibliotecas, herramientas, facilidad para el análisis estadístico y facilidad para poner el modelo en un servicio.

{{% /steps %}}

#### Lista de comprobación

- [ ] Modelo en R con el resumen interpretado.
- [ ] Mismo modelo en Python con coeficientes iguales.
- [ ] Ajuste con statsmodels.
- [ ] Bosque aleatorio comparado.
- [ ] Gráficos en los dos lenguajes.
- [ ] Valoración razonada.

---

## Práctica 1.4 · IA en Java

{{< practica num="1.4" tipo="Guiada" duracion="3 h" nivel="3" ra="RA1: d, e" teo="1.6" entorno="Python · Java · ONNX Runtime" entrega="src/java/ e informes/p1_4-java.md" >}}

{{< teoria "1.4" >}}

#### Objetivo

Determinar cómo se integra un modelo de IA en una aplicación Java.

#### Desarrollo

{{% steps %}}

1. **Exportar.** Ejecuta {{< descarga "recursos/exportar_onnx.py" >}} (necesita `demanda.py` en la misma carpeta) y comprueba que genera `demanda.onnx` y predice 20,8 viajes para la fila de ejemplo.
2. **Inspeccionar.** Abre el modelo con Netron (netron.app) y describe sus entradas, salidas y nodos.
3. **Java.** Descarga el JAR de ONNX Runtime para Java (`com.microsoft.onnxruntime:onnxruntime` en Maven Central) y ejecuta {{< descarga "recursos/Prever.java" >}}: `javac -cp onnxruntime.jar Prever.java` y `java -cp onnxruntime.jar:. Prever`. Debe dar 20,8.
4. **Ampliar.** Haz que el programa lea varias filas de un CSV y escriba las predicciones en otro, midiendo el tiempo por predicción.
5. **Weka.** Abre Weka (aplicación Java de aprendizaje automático), carga los viajes por hora en CSV y entrena un árbol M5P. Compara su error con el de Python.
6. **Valoración.** ¿Cuándo entrenarías en Java y cuándo solo ejecutarías en Java un modelo entrenado en Python?

{{% /steps %}}

#### Lista de comprobación

- [ ] Modelo exportado a ONNX.
- [ ] Estructura del modelo descrita.
- [ ] Predicción desde Java igual a la de Python.
- [ ] Predicción por lotes con medida de tiempo.
- [ ] Modelo entrenado en Weka.
- [ ] Valoración razonada.

---

## Práctica 1.5 · IA con JavaScript, en Node.js y en el navegador

{{< practica num="1.5" tipo="Guiada" duracion="3 h" nivel="3" ra="RA1: d, e" teo="1.7" entorno="Node.js · navegador · ONNX Runtime" entrega="src/js/ e informes/p1_5-javascript.md" >}}

{{< teoria "1.5" >}}

#### Objetivo

Determinar las posibilidades de JavaScript para ejecutar modelos de IA en el servidor y en el navegador.

#### Desarrollo

{{% steps %}}

1. **Node.js.** En una carpeta nueva, `npm init -y` y `npm install onnxruntime-node`. Copia `demanda.onnx` y ejecuta {{< descarga "recursos/prever.mjs" >}}. Debe dar 20,8.
2. **Navegador.** Instala `onnxruntime-web` con npm y copia a una carpeta `web/` el fichero `ort.min.js` y los ficheros `.wasm` y `.mjs` de `node_modules/onnxruntime-web/dist/`, junto con `demanda.onnx` y {{< descarga "recursos/prevision.html" >}} (renombrado a `index.html`).
3. **Servir.** Sirve la carpeta con `python3 -m http.server` y abre la página. Cambia la hora y los viajes de la hora anterior y comprueba que la predicción cambia.
4. **Privacidad.** Abre las herramientas de desarrollo del navegador (pestaña Red). ¿Se envía algún dato a un servidor al pulsar «Prever»? Explica la ventaja frente a una API.
5. **Mejorar la página.** Añade los campos que faltan (día, temperatura, lag24 y lag168) y valida que la hora esté entre 0 y 23 antes de prever.
6. **Valoración.** Compara Node.js y el navegador: qué se ejecuta dónde, quién paga el cálculo y qué pasa con un modelo grande.

{{% /steps %}}

#### Lista de comprobación

- [ ] Predicción en Node.js.
- [ ] Página con el modelo en el navegador.
- [ ] Comprobación de que no se envían datos.
- [ ] Página completada con validación.
- [ ] Comparación Node.js y navegador.

---

## Práctica 1.6 · Elegir el lenguaje

{{< practica num="1.6" tipo="Análisis" duracion="2 h" nivel="2" ra="RA1: c, e" teo="1.2 1.8" entorno="Markdown" entrega="informes/p1_6-elegir.md" >}}

{{< teoria "1.6" >}}

#### Objetivo

Determinar el lenguaje más apropiado para distintas aplicaciones y aplicaciones de IA.

#### Desarrollo

{{% steps %}}

1. **Casos.** Para cada caso, elige lenguaje y justifícalo con los criterios de la teoría: la app móvil de las furgonetas, el panel de la web pública, un estudio estadístico de la demanda para el ayuntamiento, el entrenamiento de un modelo de visión, el firmware de un sensor de anclaje y un servicio que sirve predicciones a 1 000 peticiones por segundo.
2. **Partes.** Para los casos de IA, separa entrenamiento, servicio e interfaz y elige lenguaje para cada parte.
3. **Ofertas.** Busca diez ofertas de empleo de IA o datos en España y cuenta qué lenguajes piden. ¿Coincide con lo que has visto?
4. **Matriz.** Rellena una matriz de decisión ponderada (bibliotecas, rendimiento, herramientas, soporte, integración) para el caso más complejo.

{{% /steps %}}

#### Lista de comprobación

- [ ] Seis casos con lenguaje justificado.
- [ ] Partes de los casos de IA con su lenguaje.
- [ ] Análisis de diez ofertas.
- [ ] Matriz de decisión ponderada.

---

## Tarea del proyecto · El lenguaje de cada pieza

{{< practica etiqueta="Proyecto" num="UD01" tipo="Proyecto" duracion="2 h" nivel="2" ra="RA1: a, b, c, d, e" teo="1.1 1.8" entorno="Markdown" entrega="informes/lenguajes.md" >}}

{{< teoria "1.P" >}}

#### Objetivo

Decidir con qué lenguaje se construye cada pieza del sistema de BiciTuria.

#### Desarrollo

{{% steps %}}

1. **Piezas.** Dibuja las piezas de BiciTuria: sensores de las estaciones, servidor de datos, entrenamiento de modelos, servicio de predicción, web pública, app de furgonetas y panel de gestión.
2. **Lenguaje.** Asigna un lenguaje a cada pieza con su justificación y cómo se comunicará con las demás (API, ficheros, ONNX).
3. **Pruebas.** Incluye los resultados de tus prácticas 1.2 a 1.5 como evidencia de cada decisión.

{{% /steps %}}

#### Lista de comprobación

- [ ] Diagrama de piezas.
- [ ] Lenguaje y comunicación de cada pieza justificados.
- [ ] Evidencias de las prácticas.
