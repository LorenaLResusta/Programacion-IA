---
title: "UD06 · Prácticas"
weight: 2
bookToc: true
---

# UD06 · Prácticas

{{< ra "RA2:c,d,e" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [6.1 El servicio de predicción](#práctica-61--el-servicio-de-predicción) | Guiada | ●●○ | 3 | RA2: c, d |
| [6.2 La página de previsión](#práctica-62--la-página-de-previsión) | Guiada | ●●○ | 3 | RA2: d |
| [6.3 Pruebas automáticas](#práctica-63--pruebas-automáticas) | Guiada | ●●○ | 3 | RA2: e |
| [6.4 El contenedor](#práctica-64--el-contenedor) | Guiada | ●●○ | 3 | RA2: d |
| [6.5 Registrar y evaluar en uso](#práctica-65--registrar-y-evaluar-en-uso) | Análisis | ●●○ | 2 | RA2: e |
| [6.6 Programar con un asistente](#práctica-66--programar-con-un-asistente) | Investigación | ●●○ | 2 | RA2: c, e |
| [Tarea del proyecto · La aplicación de previsión](#tarea-del-proyecto--la-aplicación-de-previsión) | Proyecto | ●●○ | 2 | RA2: c, d, e |
| **Total** | | | **18 h** | |

---

## Práctica 6.1 · El servicio de predicción

{{< practica num="6.1" tipo="Guiada" duracion="3 h" nivel="2" ra="RA2: c, d" teo="6.1 6.2" entorno="Python · FastAPI · ONNX Runtime" entrega="servicio/app/main.py e informes/p6_1-servicio.md" >}}

{{< teoria "6.1" >}}

#### Objetivo

Implementar un servicio web que valida las entradas y ejecuta el modelo de la demanda.

#### Desarrollo

{{% steps %}}

1. **Proyecto.** Descarga [servicio.zip](/recursos/servicio.zip) y descomprímelo en `servicio/`. Copia en `servicio/app/` el `demanda.onnx` que generaste en la unidad 1 e instala las dependencias de `requirements.txt` y `requirements-dev.txt`.
2. **Leer.** Abre {{< descarga "recursos/servicio/app/main.py" >}} y explica qué hace cada parte: la carga del modelo, la clase `Consulta`, las rutas `/salud` y `/prediccion`, la función `registrar` y el montaje de la página.
3. **Arrancar.** Ejecuta `uv run uvicorn app.main:app --reload` desde `servicio/` y abre `http://localhost:8000/docs`. Prueba la previsión con el ejemplo (20,8 viajes).
4. **Errores.** Desde `/docs` o con `curl`, envía una hora 30, un día «lunes», una petición sin `lag24` y otra con un campo de más. Anota el código y el mensaje de cada respuesta.
5. **Ampliar.** Añade una ruta `GET /prediccion/dia` que reciba el día, la temperatura y los viajes de las últimas horas y devuelva la previsión de las 24 horas siguientes, usando cada previsión como `lag1` de la siguiente. ¿Qué problema tiene encadenar previsiones?
6. **Versión.** Haz que la versión del modelo se lea de la variable de entorno `MODELO_VERSION` y compruébalo en `/salud`.

{{% /steps %}}

#### Lista de comprobación

- [ ] Servicio arrancado con el modelo propio.
- [ ] Código explicado parte por parte.
- [ ] Documentación interactiva probada.
- [ ] Cuatro errores con su código y mensaje.
- [ ] Ruta de previsión de 24 horas y problema explicado.
- [ ] Versión configurable.

---

## Práctica 6.2 · La página de previsión

{{< practica num="6.2" tipo="Guiada" duracion="3 h" nivel="2" ra="RA2: d" teo="6.3" entorno="HTML · JavaScript" entrega="servicio/web/ e informes/p6_2-pagina.md" >}}

{{< teoria "6.2" >}}

#### Objetivo

Consumir el servicio desde una página web accesible con JavaScript.

#### Desarrollo

{{% steps %}}

1. **Probar.** Con el servicio arrancado, abre `http://localhost:8000/` y calcula una previsión. Abre las herramientas de desarrollo del navegador y localiza la petición en la pestaña de red: método, cuerpo, código y tiempo.
2. **Errores.** Quita el atributo `max` del campo de la hora con las herramientas de desarrollo y envía 30. Comprueba que el servidor lo rechaza y que la página muestra el mensaje. ¿Por qué no basta con validar en el navegador?
3. **Gráfico.** Añade a la página un gráfico de las 24 horas con la ruta de la práctica 6.1, dibujado con un `<canvas>` o con SVG, sin bibliotecas externas.
4. **Accesibilidad.** Comprueba que todos los campos tienen etiqueta, que se puede usar solo con el teclado y que el resultado se anuncia (`aria-live`). Pasa una herramienta de accesibilidad del navegador.
5. **CORS.** Sirve la página desde otro puerto (`python3 -m http.server 9000` dentro de `web/`) y explica el error que aparece en la consola. ¿Cómo lo resolverías en FastAPI y por qué no conviene abrirlo a cualquier origen?

{{% /steps %}}

#### Lista de comprobación

- [ ] Petición analizada en las herramientas de desarrollo.
- [ ] Validación del servidor comprobada.
- [ ] Gráfico de 24 horas sin bibliotecas.
- [ ] Accesibilidad revisada.
- [ ] Error de CORS explicado y resuelto con un origen concreto.

---

## Práctica 6.3 · Pruebas automáticas

{{< practica num="6.3" tipo="Guiada" duracion="3 h" nivel="2" ra="RA2: e" teo="6.4" entorno="Python · pytest · GitHub Actions" entrega="servicio/tests/ y .github/workflows/pruebas.yml" >}}

{{< teoria "6.3" >}}

#### Objetivo

Probar el servicio y el modelo de forma automática en cada cambio.

#### Desarrollo

{{% steps %}}

1. **Ejecutar.** Lanza `uv run pytest -q` desde `servicio/` y comprueba que pasan las nueve pruebas de {{< descarga "recursos/servicio/tests/test_app.py" >}}.
2. **Romper.** Cambia el límite de la hora a 24 en `Consulta` y comprueba qué prueba falla. Vuelve a dejarlo bien.
3. **Comportamiento.** Añade dos pruebas de comportamiento: con más viajes en la hora anterior la previsión no baja, y la previsión de las 3 de la madrugada es menor que la de las 8. ¿Se cumplen siempre con un árbol de regresión?
4. **Ruta nueva.** Escribe pruebas para la ruta de 24 horas de la práctica 6.1.
5. **Cobertura.** Instala `pytest-cov` y mide qué porcentaje del código cubren las pruebas.
6. **Integración continua.** Escribe un flujo de GitHub Actions que instale las dependencias y ejecute las pruebas en cada *push*. Como el modelo no se sube al repositorio, genéralo en el flujo con `exportar_onnx.py` o guárdalo como artefacto.

{{% /steps %}}

#### Lista de comprobación

- [ ] Nueve pruebas en verde.
- [ ] Prueba que detecta el fallo introducido.
- [ ] Dos pruebas de comportamiento.
- [ ] Pruebas de la ruta nueva.
- [ ] Cobertura medida.
- [ ] Flujo de integración continua.

---

## Práctica 6.4 · El contenedor

{{< practica num="6.4" tipo="Guiada" duracion="3 h" nivel="2" ra="RA2: d" teo="6.5" entorno="Docker · Docker Compose" entrega="servicio/Dockerfile, servicio/compose.yaml, servicio/.dockerignore e informes/p6_4-contenedor.md" >}}

{{< teoria "6.4" >}}

#### Objetivo

Empaquetar el servicio en una imagen segura y desplegarlo con Docker Compose.

#### Desarrollo

{{% steps %}}

1. **Leer.** Explica cada línea del {{< descarga "recursos/servicio/Dockerfile" >}}: por qué se copia `requirements.txt` antes que el código, para qué sirve `USER` y qué comprueba `HEALTHCHECK`.
2. **Ignorar.** Crea un `.dockerignore` con `registros/`, `tests/`, `__pycache__/` y `.env`.
3. **Construir.** Construye y arranca con `docker compose up -d --build`. Comprueba el tamaño de la imagen (unos 440 MB), el estado de salud con `docker ps` y los registros con `docker compose logs`.
4. **Permisos.** Si el registro de predicciones falla al escribir en la carpeta montada, explica por qué (el usuario del contenedor no es el tuyo) y resuélvelo sin volver a usar root.
5. **Caché.** Cambia una línea de `main.py` y vuelve a construir. ¿Qué capas se reutilizan? ¿Y si cambias `requirements.txt`?
6. **Análisis.** Analiza la imagen con Trivy o Docker Scout y anota las vulnerabilidades más graves. ¿Cómo las reducirías?

{{% /steps %}}

#### Lista de comprobación

- [ ] Dockerfile explicado.
- [ ] `.dockerignore` creado.
- [ ] Servicio en contenedor con estado de salud correcto.
- [ ] Problema de permisos resuelto sin root.
- [ ] Caché de capas comprobada.
- [ ] Imagen analizada.

---

## Práctica 6.5 · Registrar y evaluar en uso

{{< practica num="6.5" tipo="Análisis" duracion="2 h" nivel="2" ra="RA2: e" teo="6.6 6.7" entorno="Python · pandas" entrega="informes/p6_5-evaluacion-uso.md" >}}

{{< teoria "6.5" >}}

#### Objetivo

Medir el error del modelo en uso a partir de su registro y detectar la deriva.

#### Desarrollo

{{% steps %}}

1. **Simular.** Con el servicio en marcha, copia `demanda.py` y la carpeta `datos/` junto a {{< descarga "recursos/servicio/simular_uso.py" >}} y ejecuta `python3 simular_uso.py 2026-11-01 2026-12-31`. Deberías obtener 1464 previsiones registradas.
2. **Evaluar.** Ejecuta {{< descarga "recursos/servicio/evaluar_uso.py" >}} sobre el registro. Anota el MAE en uso y las semanas con alerta.
3. **Explicar.** Compara el error en uso con el de validación y explica por qué la semana de Navidad dispara la alerta.
4. **Latencia.** Calcula la latencia media y el percentil 95 del registro. ¿Es un cuello de botella el modelo?
5. **Proponer.** Propón y, si te da tiempo, prueba una mejora: una variable de festivo, reentrenar con más meses o una regla que avise al equipo de reparto en los festivos.

{{% /steps %}}

#### Lista de comprobación

- [ ] Uso simulado con 1464 previsiones.
- [ ] MAE en uso y alertas.
- [ ] Deriva explicada.
- [ ] Latencia media y percentil 95.
- [ ] Mejora propuesta.

---

## Práctica 6.6 · Programar con un asistente

{{< practica num="6.6" tipo="Investigación" duracion="2 h" nivel="2" ra="RA2: c, e" teo="6.8" entorno="Asistente de programación · Git" entrega="informes/p6_6-asistente.md" >}}

{{< teoria "6.6" >}}

#### Objetivo

Usar un asistente de programación con criterio y revisar lo que produce.

#### Desarrollo

{{% steps %}}

1. **Política.** Lee la política de privacidad del asistente que vayas a usar (el que te indique el centro) y anota qué hace con tu código.
2. **Tarea.** Pídele que añada al servicio una ruta `GET /estadisticas` que devuelva el número de previsiones registradas y la media de las últimas 24 horas, con sus pruebas.
3. **Revisar.** Revisa el código propuesto línea a línea: ¿funciona?, ¿lee el registro de forma eficiente?, ¿maneja un registro vacío?, ¿las pruebas comprueban algo de verdad? Ejecuta las pruebas.
4. **Buscar fallos.** Pídele que explique una parte del código que no entiendas y comprueba la explicación en la documentación oficial. Anota cualquier invención.
5. **Valorar.** Escribe qué te ha ahorrado, qué has tenido que corregir y en qué casos no lo usarías.

{{% /steps %}}

#### Lista de comprobación

- [ ] Política de datos del asistente.
- [ ] Ruta y pruebas generadas.
- [ ] Revisión línea a línea con las pruebas ejecutadas.
- [ ] Explicación contrastada.
- [ ] Valoración del uso.

---

## Tarea del proyecto · La aplicación de previsión

{{< practica etiqueta="Proyecto" num="UD06" tipo="Proyecto" duracion="2 h" nivel="2" ra="RA2: c, d, e" teo="6.1 6.7" entorno="FastAPI · Docker" entrega="servicio/ e informes/aplicacion.md" >}}

{{< teoria "6.P" >}}

#### Objetivo

Entregar la aplicación de previsión completa, probada y desplegable.

#### Desarrollo

{{% steps %}}

1. **Modelo.** Sirve tu mejor modelo exportado a ONNX (el de la unidad 1 o tu red de la unidad 5, adaptando las entradas).
2. **Aplicación.** Reúne el servicio, la página con el gráfico, las pruebas, el contenedor y el flujo de integración continua.
3. **Evaluación.** Incluye el informe de evaluación en uso.
4. **Manual.** Escribe en el informe cómo se arranca, cómo se prueba y cómo se cambia el modelo.

{{% /steps %}}

#### Lista de comprobación

- [ ] Mejor modelo servido.
- [ ] Servicio, página, pruebas, contenedor e integración continua.
- [ ] Evaluación en uso.
- [ ] Manual de uso.
