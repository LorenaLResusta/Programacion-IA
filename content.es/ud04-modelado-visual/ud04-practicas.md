---
title: "UD04 · Prácticas"
weight: 2
bookToc: true
---

# UD04 · Prácticas

{{< ra "RA2:b,c,e" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [4.1 Primer flujo en KNIME](#práctica-41--primer-flujo-en-knime) | Guiada | ●○○ | 2 | RA2: b |
| [4.2 Preparar los datos con nodos](#práctica-42--preparar-los-datos-con-nodos) | Guiada | ●●○ | 2,5 | RA2: b, c |
| [4.3 Modelar y evaluar](#práctica-43--modelar-y-evaluar) | Guiada | ●●○ | 2,5 | RA2: c, e |
| [4.4 El mismo flujo en Orange](#práctica-44--el-mismo-flujo-en-orange) | Autónoma | ●●○ | 1,5 | RA2: b, e |
| [4.5 AutoML](#práctica-45--automl) | Guiada | ●●○ | 1,5 | RA2: c, e |
| [Tarea del proyecto · El flujo visual de la demanda](#tarea-del-proyecto--el-flujo-visual-de-la-demanda) | Proyecto | ●●○ | 2 | RA2: b, c, e |
| **Total** | | | **12 h** | |

---

## Práctica 4.1 · Primer flujo en KNIME

{{< practica num="4.1" tipo="Guiada" duracion="2 h" nivel="1" ra="RA2: b" teo="4.1 4.2" entorno="KNIME Analytics Platform" entrega="knime/p4_1-primer-flujo.knwf e informes/p4_1-knime.md" >}}

{{< teoria "4.1" >}}

#### Objetivo

Conocer el entorno de KNIME y construir un flujo sencillo de lectura, filtrado y gráfico.

#### Desarrollo

{{% steps %}}

1. **Instalar.** Descarga KNIME Analytics Platform desde su web oficial, crea un espacio de trabajo en `knime/` y localiza el repositorio de nodos, el explorador, la descripción de nodos y el lienzo.
2. **Leer.** Arrastra un **CSV Reader**, configúralo con `datos/estaciones.csv` y ejecútalo. Abre la tabla de salida y comprueba los tipos de cada columna.
3. **Filtrar.** Añade un **Row Filter** que deje las estaciones con 25 anclajes o más (deberían quedar 29) y un **Column Filter** que deje nombre, barrio y capacidad.
4. **Agrupar.** Con **GroupBy**, calcula el número de estaciones y la capacidad total de cada barrio.
5. **Gráfico.** Añade un **Bar Chart** con la capacidad por barrio y ábrelo.
6. **Semáforos.** Cambia la configuración del Row Filter y observa cómo cambian los semáforos de los nodos siguientes. Anota qué significa cada color.
7. **Exportar.** Añade anotaciones que expliquen cada parte del flujo y expórtalo como `.knwf`.

{{% /steps %}}

#### Lista de comprobación

- [ ] Entorno instalado y partes identificadas.
- [ ] Lectura con tipos comprobados.
- [ ] Filtros de filas y columnas (29 estaciones).
- [ ] Agrupación por barrio y gráfico.
- [ ] Semáforos explicados.
- [ ] Flujo anotado y exportado.

---

## Práctica 4.2 · Preparar los datos con nodos

{{< practica num="4.2" tipo="Guiada" duracion="2,5 h" nivel="2" ra="RA2: b, c" teo="4.2 4.3" entorno="KNIME Analytics Platform" entrega="knime/p4_2-tabla-horas.knwf, datos/tabla_demanda.csv e informes/p4_2-preparar.md" >}}

{{< teoria "4.2" >}}

#### Objetivo

Recolectar y manipular datos con nodos hasta obtener la tabla de demanda por horas.

#### Desarrollo

{{% steps %}}

1. **Viajes por hora.** Lee `viajes.csv` con **CSV Reader** y asegúrate de que `inicio` es de tipo fecha y hora (si no, usa **String to Date&Time**). Redondea `inicio` a la hora con **Round Date&Time** y cuenta los viajes de cada hora con **GroupBy**.
2. **Tiempo.** Lee el tiempo. Si **JSON Reader** con la ruta `$.datos[*]` y **JSON to Table** te dan problemas, descarga {{< descarga "recursos/tiempo_csv.py" >}} y conviértelo antes a CSV. Une las dos tablas por la hora con **Joiner**. ¿Qué tipo de unión eliges y por qué?
3. **Variables.** Con **Extract Date&Time Fields**, obtén la hora del día y el día de la semana. Con **Expression** o **Rule Engine**, crea `finde` (1 en sábado o domingo).
4. **Retardos.** Ordena por hora con **Sorter** y usa **Lag Column** para crear `lag1` y `lag24`. Quita las filas sin retardo.
5. **Comprobar.** Comprueba que salen unas 8600 filas con una media cercana a 10,3 viajes por hora. Compara las primeras filas con las que da la función `demanda()` de la unidad 1.
6. **Guardar.** Escribe la tabla con **CSV Writer** en `datos/tabla_demanda.csv` y agrupa los nodos de preparación en un **componente** con nombre.

{{% /steps %}}

#### Lista de comprobación

- [ ] Viajes contados por hora.
- [ ] Tiempo unido con el tipo de unión justificado.
- [ ] Hora, día y `finde` creados.
- [ ] Retardos creados en orden.
- [ ] Tabla comprobada (unas 8600 filas, media de 10,3).
- [ ] Tabla guardada y preparación en un componente.

---

## Práctica 4.3 · Modelar y evaluar

{{< practica num="4.3" tipo="Guiada" duracion="2,5 h" nivel="2" ra="RA2: c, e" teo="4.4 4.5" entorno="KNIME Analytics Platform" entrega="knime/p4_3-modelo.knwf e informes/p4_3-evaluar.md" >}}

{{< teoria "4.3" >}}

#### Objetivo

Entrenar modelos predefinidos con nodos y evaluar sus resultados frente a una referencia.

#### Desarrollo

{{% steps %}}

1. **Partir.** Añade un **Table Partitioner** (en versiones anteriores, **Partitioning**) que tome el 75 % **primero** para entrenar. Explica por qué no se parte al azar.
2. **Referencia.** Con **GroupBy** sobre el entrenamiento, calcula la media de viajes por hora y `finde`; únela a la parte de evaluación con **Joiner** y mide su error con **Numeric Scorer**. Deberías obtener un MAE cercano a 2,9.
3. **Bosque.** Entrena un **Random Forest Learner (Regression)** con `hora`, `finde`, `temp`, `lluvia_mm`, `lag1` y `lag24`, aplícalo con su **Predictor** y evalúalo con **Numeric Scorer**.
4. **Otros modelos.** Repite con **Linear Regression Learner** y con un árbol de regresión. Haz una tabla con MAE y R² de los cuatro.
5. **Al azar.** Cambia el partidor a muestreo aleatorio y vuelve a evaluar el bosque. ¿Mejora? ¿Es un resultado en el que confiarías?
6. **Gráfico.** Dibuja con **Line Plot** una semana de viajes reales y predichos.

{{% /steps %}}

#### Lista de comprobación

- [ ] Partición cronológica justificada.
- [ ] Referencia sin modelo medida.
- [ ] Bosque aleatorio entrenado y evaluado.
- [ ] Tabla de cuatro resultados.
- [ ] Partición aleatoria comparada y explicada.
- [ ] Gráfico de una semana.

---

## Práctica 4.4 · El mismo flujo en Orange

{{< practica num="4.4" tipo="Autónoma" duracion="1,5 h" nivel="2" ra="RA2: b, e" teo="4.6" entorno="Orange" entrega="orange/p4_4-flujo.ows e informes/p4_4-orange.md" >}}

{{< teoria "4.4" >}}

#### Objetivo

Reproducir el modelado en otro entorno visual y comparar las dos herramientas.

#### Desarrollo

{{% steps %}}

1. **Instalar.** Instala Orange (`uv add orange3`, o el instalador oficial) y ábrelo con `uv run orange-canvas`.
2. **Flujo.** Lee `datos/tabla_demanda.csv` con **File**, marca `viajes` como objetivo con **Select Columns** y parte los datos con **Data Sampler** (o prepara dos ficheros, entrenamiento y evaluación, para respetar el orden temporal).
3. **Modelos.** Conecta **Linear Regression**, **Tree** y **Random Forest** a **Test and Score** con la opción de evaluar con datos de prueba.
4. **Comparar.** Compara los MAE con los de KNIME. Con Orange se obtuvo un MAE de 2,85 para el bosque, 3,64 para la lineal y 3,84 para el árbol. ¿Por qué no salen exactamente iguales que en KNIME?
5. **Valorar.** Compara KNIME y Orange en facilidad, nodos disponibles, visualización y uso en empresa.

{{% /steps %}}

#### Lista de comprobación

- [ ] Orange instalado.
- [ ] Flujo con la partición temporal respetada.
- [ ] Tres modelos evaluados.
- [ ] Diferencias con KNIME explicadas.
- [ ] Comparación de las dos herramientas.

---

## Práctica 4.5 · AutoML

{{< practica num="4.5" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA2: c, e" teo="4.7 4.8" entorno="Python · FLAML" entrega="src/automl.py e informes/p4_5-automl.md" >}}

{{< teoria "4.5" >}}

#### Objetivo

Buscar un modelo con AutoML y valorar lo que aporta y lo que no.

#### Desarrollo

{{% steps %}}

1. **Instalar.** Instala FLAML con `uv add "flaml[automl]"`.
2. **Buscar.** Escribe `src/automl.py` que lea `datos/tabla_demanda.csv`, separe el 75 % inicial y lance FLAML con `metric="mae"`, `split_type="time"` y un presupuesto de 60 segundos.
3. **Resultado.** Anota el mejor algoritmo, su error de validación y su error en el 25 % final. Con estas variables se obtuvo LightGBM y un MAE de 2,80.
4. **Presupuesto.** Repite con 10 y con 300 segundos. ¿Compensa esperar más?
5. **Límites.** Explica qué decisiones del proceso has tomado tú y no el AutoML (variables, partición, métrica) y qué pasaría si hubieras partido al azar.

{{% /steps %}}

#### Lista de comprobación

- [ ] Búsqueda con partición temporal.
- [ ] Mejor modelo y errores anotados.
- [ ] Tres presupuestos comparados.
- [ ] Decisiones humanas identificadas.

---

## Tarea del proyecto · El flujo visual de la demanda

{{< practica etiqueta="Proyecto" num="UD04" tipo="Proyecto" duracion="2 h" nivel="2" ra="RA2: b, c, e" teo="4.3 4.8" entorno="KNIME · Markdown" entrega="knime/demanda.knwf e informes/flujo-visual.md" >}}

{{< teoria "4.P" >}}

#### Objetivo

Entregar un flujo visual completo y documentado del predictor de demanda.

#### Desarrollo

{{% steps %}}

1. **Flujo.** Reúne en un único flujo de KNIME la preparación (como componente), la partición, la referencia, el mejor modelo y la evaluación, con anotaciones.
2. **Informe.** Resume los resultados de KNIME, Orange, AutoML y el código de las unidades anteriores en una tabla.
3. **Recomendación.** Explica qué parte del trabajo dejarías en el entorno visual y qué parte pasarías a código para ponerla en producción.

{{% /steps %}}

#### Lista de comprobación

- [ ] Flujo completo y anotado.
- [ ] Tabla comparativa de herramientas.
- [ ] Recomendación de uso visual y código.
