---
title: "UD08 · Prácticas"
weight: 2
bookToc: true
---

# UD08 · Prácticas

{{< ra "RA4:a,b,c,d" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [8.1 El modelo de negocio de BiciTuria](#práctica-81--el-modelo-de-negocio-de-bicituria) | Cooperativa | ●○○ | 2 | RA4: a |
| [8.2 Clientes y activos](#práctica-82--clientes-y-activos) | Análisis | ●●○ | 2,5 | RA4: b |
| [8.3 Automatizar un proceso con BPM](#práctica-83--automatizar-un-proceso-con-bpm) | Guiada | ●●○ | 3 | RA4: c |
| [8.4 Un robot de software](#práctica-84--un-robot-de-software) | Guiada | ●●○ | 3 | RA4: c, d |
| [8.5 Mantenimiento predictivo y retorno](#práctica-85--mantenimiento-predictivo-y-retorno) | Análisis | ●●○ | 2,5 | RA4: c, d |
| [Tarea del proyecto · El plan de automatización](#tarea-del-proyecto--el-plan-de-automatización) | Proyecto | ●●● | 2 | RA4: a, b, c, d |
| **Total** | | | **15 h** | |

---

## Práctica 8.1 · El modelo de negocio de BiciTuria

{{< practica num="8.1" tipo="Cooperativa" duracion="2 h" nivel="1" ra="RA4: a" teo="8.1 8.2" entorno="Lienzo de modelo de negocio" entrega="informes/p8_1-modelo-negocio.md" >}}

{{< teoria "8.1" >}}

#### Objetivo

Describir el modelo de negocio de BiciTuria y proponer nuevas estrategias apoyadas en sus datos.

#### Desarrollo

{{% steps %}}

1. **Lienzo.** En grupo, rellenad los nueve bloques del lienzo de modelo de negocio de BiciTuria tal como funciona hoy.
2. **Ingresos.** Con `usuarios.csv`, calculad cuántos abonados hay de cada tipo (3647 anuales, 1430 mensuales y 923 ocasionales) y, con unos precios inventados y razonables, los ingresos anuales de cada fuente.
3. **Comparar.** Buscad un servicio público de bicicletas real y una empresa privada de patinetes o bicis compartidas, y comparad sus modelos de negocio con el de BiciTuria.
4. **Proponer.** Proponed dos cambios de estrategia o de modelo de negocio (por ejemplo, un modelo de datos para el ayuntamiento o una API abierta) y modificad el lienzo. Indicad qué datos y qué tecnología necesitaría cada uno.
5. **Límites.** Explicad qué condiciones legales y éticas tendría vender información derivada de los viajes.

{{% /steps %}}

#### Lista de comprobación

- [ ] Lienzo actual completo.
- [ ] Ingresos por tipo de abono.
- [ ] Comparación con dos servicios reales.
- [ ] Dos propuestas con su lienzo.
- [ ] Límites legales y éticos.

---

## Práctica 8.2 · Clientes y activos

{{< practica num="8.2" tipo="Análisis" duracion="2,5 h" nivel="2" ra="RA4: b" teo="8.3" entorno="Python · pandas" entrega="src/clientes_activos.py e informes/p8_2-clientes-activos.md" >}}

{{< teoria "8.2" >}}

#### Objetivo

Analizar con datos la relación con los clientes y su efecto en la gestión de los activos.

#### Desarrollo

{{% steps %}}

1. **Clientes inactivos.** Une usuarios y viajes y calcula cuántos usuarios no han hecho ningún viaje en todo el año (100) y cuántos no viajan desde el 1 de octubre (941). ¿Qué haría un CRM con esa lista?
2. **Segmentos.** Compara los viajes medios por tipo de abono. ¿Hay diferencias? ¿Qué te dice eso de los datos sintéticos y qué esperarías en un servicio real?
3. **Ficha del activo.** Construye una tabla de activos con una fila por bici: viajes, kilómetros, incidencias y última incidencia. ¿Cuántas bicis tienen 8 incidencias o más (18)?
4. **Prioridades.** Propón una regla para retirar bicis de la calle y revisarlas a fondo, y calcula cuántas retirarías.
5. **Relación.** Explica en el informe cómo cambia la forma de gestionar las bicis, las estaciones y el personal cuando el cliente paga por el uso y no por la propiedad.

{{% /steps %}}

#### Lista de comprobación

- [ ] Clientes inactivos calculados.
- [ ] Segmentos comparados.
- [ ] Tabla de activos por bici.
- [ ] Regla de retirada y su efecto.
- [ ] Relación entre clientes y activos explicada.

---

## Práctica 8.3 · Automatizar un proceso con BPM

{{< practica num="8.3" tipo="Guiada" duracion="3 h" nivel="2" ra="RA4: c" teo="8.5" entorno="bpmn.io · Python · SpiffWorkflow" entrega="procesos/incidencia.bpmn, procesos/proceso.py e informes/p8_3-bpm.md" >}}

{{< teoria "8.3" >}}

#### Objetivo

Modelar un proceso en BPMN y ejecutarlo con un motor de procesos.

#### Desarrollo

{{% steps %}}

1. **Ver el proceso.** Descarga {{< descarga "recursos/incidencia.bpmn" >}} y ábrelo en el modelador web de bpmn.io (demo.bpmn.io). Como el fichero no trae la parte gráfica, el modelador no lo dibujará: recrea el diagrama a mano con los mismos elementos e identificadores y guárdalo. Señala eventos, tareas de script, la tarea de usuario y las pasarelas.
2. **Ejecutar.** Instala `spiffworkflow`, descarga {{< descarga "recursos/proceso.py" >}} y ejecuta `python3 proceso.py datos/incidencias.csv --n 2500 --auto`. Anota cuántas incidencias van a cada equipo (2068 al taller y 432 a estaciones) y cuántas bicis se bloquean (608).
3. **Tarea de usuario.** Crea un CSV con una incidencia que las reglas no clasifiquen («la app se cuelga al pagar») y ejecútalo sin `--auto`. Comprueba que el motor se detiene en la tarea de usuario y espera tu respuesta.
4. **Nueva rama.** Añade al proceso la categoría `app`, con una tarea que asigne la incidencia al equipo de software. Modifica el diagrama y el XML y pruébalo.
5. **Temporizador.** Investiga los eventos de temporizador de BPMN y describe cómo añadirías «si en 48 horas la orden no está cerrada, avisar al responsable».
6. **Medir.** Añade al programa el tiempo que tarda cada caso y un recuento por camino. ¿Qué indicadores del proceso le interesarían a la dirección?

{{% /steps %}}

#### Lista de comprobación

- [ ] Diagrama recreado e identificados sus elementos.
- [ ] Proceso ejecutado con los recuentos.
- [ ] Tarea de usuario probada.
- [ ] Rama `app` añadida y probada.
- [ ] Temporizador descrito.
- [ ] Indicadores del proceso.

---

## Práctica 8.4 · Un robot de software

{{< practica num="8.4" tipo="Guiada" duracion="3 h" nivel="2" ra="RA4: c, d" teo="8.6 8.9" entorno="Python · Playwright" entrega="rpa/robot.py e informes/p8_4-robot.md" >}}

{{< teoria "8.4" >}}

#### Objetivo

Construir un robot que rellena formularios en una aplicación sin API y evaluar su conveniencia.

#### Desarrollo

{{% steps %}}

1. **A mano.** Descarga {{< descarga "recursos/taller.html" >}}, ábrelo en el navegador y da de alta tres órdenes a mano. Cronometra cuánto tardas en cada una.
2. **Robot.** Instala Playwright (`uv add playwright` y `uv run playwright install chromium`), descarga {{< descarga "recursos/robot.py" >}} y ejecútalo con `--ver` para ver cómo rellena el formulario. Comprueba que crea las diez órdenes.
3. **Romperlo.** Cambia en una copia de `taller.html` la etiqueta «Avería» por «Tipo de avería». ¿Qué pasa? Haz el robot más robusto y explica qué otras cosas podrían romperlo.
4. **Fila mala.** Añade una incidencia con una bici mal escrita («B12»). Comprueba que el robot la anota y sigue con las demás.
5. **Registro.** Haz que el robot guarde en un CSV cada orden creada o fallida con su hora, para poder auditar lo que ha hecho.
6. **Evaluar.** Calcula el ROI del robot con tus tiempos de los pasos 1 y 2 y los supuestos del apartado 9. ¿Qué harías si el taller ofreciera mañana una API?

{{% /steps %}}

#### Lista de comprobación

- [ ] Tiempo manual medido.
- [ ] Robot ejecutado con diez órdenes.
- [ ] Robot más robusto ante cambios.
- [ ] Fila errónea tratada sin parar.
- [ ] Registro de auditoría.
- [ ] ROI calculado y alternativa valorada.

---

## Práctica 8.5 · Mantenimiento predictivo y retorno

{{< practica num="8.5" tipo="Análisis" duracion="2,5 h" nivel="2" ra="RA4: c, d" teo="8.7 8.9" entorno="Python · pandas" entrega="src/mantenimiento.py e informes/p8_5-mantenimiento.md" >}}

{{< teoria "8.5" >}}

#### Objetivo

Comparar estrategias de mantenimiento con datos y calcular su retorno.

#### Desarrollo

{{% steps %}}

1. **Ejecutar.** Descarga {{< descarga "recursos/mantenimiento.py" >}} y ejecútalo. Anota el ritmo de descarga, el error de la previsión a seis meses (0,19 puntos) y la fecha en que los sensores llegarán al 50 %.
2. **Umbral.** Repite con umbrales del 60 % y del 40 %. ¿Qué umbral elegirías y por qué?
3. **Señal.** Comprueba si los kilómetros o los viajes de cada bici sirven para predecir sus incidencias (calcula la correlación). ¿Construirías un modelo predictivo de averías con estos datos?
4. **Costes.** Para 300 estaciones, con una batería a 15 €, una visita planificada a 20 € y una visita urgente a 60 €, calcula el coste anual del mantenimiento correctivo (todas fallan por sorpresa), del preventivo (cambio cada 12 meses) y del predictivo (cambio al llegar al umbral, en rutas planificadas).
5. **Retorno.** Si el sistema predictivo cuesta 2000 € de desarrollo y 500 € al año, calcula su ROI frente al preventivo y el plazo de recuperación.
6. **Conveniencia.** Explica qué beneficios no económicos tiene cada estrategia y en qué casos no merecería la pena el predictivo.

{{% /steps %}}

#### Lista de comprobación

- [ ] Previsión de las baterías anotada.
- [ ] Umbral elegido y justificado.
- [ ] Señal de los kilómetros comprobada.
- [ ] Coste de tres estrategias.
- [ ] ROI y plazo de recuperación.
- [ ] Conveniencia valorada.

---

## Tarea del proyecto · El plan de automatización

{{< practica etiqueta="Proyecto" num="UD08" tipo="Proyecto" duracion="2 h" nivel="3" ra="RA4: a, b, c, d" teo="8.1 8.9" entorno="Markdown" entrega="informes/plan-automatizacion.md" >}}

{{< teoria "8.P" >}}

#### Objetivo

Proponer a la dirección de BiciTuria un plan de automatización justificado.

#### Desarrollo

{{% steps %}}

1. **Procesos.** Haz un inventario de los procesos de BiciTuria (atención al cliente, incidencias, reparto, mantenimiento, facturación) con su volumen y el tiempo que consumen.
2. **Modelo.** Para cada uno, elige el modelo de automatización más conveniente (ninguno, BPM, RPA, IA predictiva, agente de IA) y justifícalo con la tabla del apartado 9.
3. **Retorno.** Calcula el ROI de las dos automatizaciones más prometedoras con lo medido en las prácticas.
4. **Riesgos y personas.** Describe los riesgos, las medidas y qué pasará con las personas que hacían esas tareas.
5. **Hoja de ruta.** Ordena las automatizaciones en el tiempo y relaciona el plan con el modelo de negocio de la práctica 8.1.

{{% /steps %}}

#### Lista de comprobación

- [ ] Inventario de procesos.
- [ ] Modelo elegido y justificado para cada proceso.
- [ ] ROI de dos automatizaciones.
- [ ] Riesgos y plan para las personas.
- [ ] Hoja de ruta relacionada con el modelo de negocio.
