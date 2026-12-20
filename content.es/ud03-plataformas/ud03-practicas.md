---
title: "UD03 · Prácticas"
weight: 2
bookToc: true
---

# UD03 · Prácticas

{{< ra "RA2:a" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [3.1 Mapa de plataformas](#práctica-31--mapa-de-plataformas) | Investigación | ●○○ | 2 | RA2: a |
| [3.2 Consumir una API de IA](#práctica-32--consumir-una-api-de-ia) | Guiada | ●●○ | 3 | RA2: a |
| [3.3 Un modelo de lenguaje local](#práctica-33--un-modelo-de-lenguaje-local) | Guiada | ●●○ | 3 | RA2: a |
| [3.4 Un asistente por intenciones](#práctica-34--un-asistente-por-intenciones) | Guiada | ●●○ | 3 | RA2: a |
| [3.5 Evaluar plataformas](#práctica-35--evaluar-plataformas) | Análisis | ●●○ | 2 | RA2: a |
| [Tarea del proyecto · La plataforma para BiciTuria](#tarea-del-proyecto--la-plataforma-para-bicituria) | Proyecto | ●●○ | 2 | RA2: a |
| **Total** | | | **15 h** | |

---

## Práctica 3.1 · Mapa de plataformas

{{< practica num="3.1" tipo="Investigación" duracion="2 h" nivel="1" ra="RA2: a" teo="3.1 3.2" entorno="Navegador · Markdown" entrega="informes/p3_1-mapa-plataformas.md" >}}

{{< teoria "3.1" >}}

#### Objetivo

Identificar las principales plataformas de IA y clasificarlas por nivel de servicio.

#### Desarrollo

{{% steps %}}

1. **Tabla.** Completa la tabla del apartado 2 con los nombres **actuales** de cada servicio, consultando la documentación oficial de AWS, Microsoft, Google e IBM. Anota la fecha de consulta: los nombres cambian.
2. **Niveles.** Clasifica cada servicio en uno de los cinco niveles del apartado 1 y justifica los casos dudosos.
3. **Precios.** Para un servicio de análisis de texto de dos proveedores, calcula cuánto costaría analizar las 2500 incidencias de un año (unos 50 caracteres cada una) y cuánto si BiciTuria creciera a 250 000.
4. **Región.** Comprueba en qué regiones europeas está disponible cada servicio y si el proveedor ofrece contrato de encargo de tratamiento.
5. **Gratis para aprender.** Investiga qué ofrecen AWS Academy, Azure for Students y Google Cloud para estudiantes, y qué límites tienen.

{{% /steps %}}

#### Lista de comprobación

- [ ] Tabla de servicios con nombres actuales y fecha.
- [ ] Clasificación por niveles.
- [ ] Coste calculado para dos volúmenes.
- [ ] Regiones europeas y contrato.
- [ ] Opciones gratuitas para estudiantes.

---

## Práctica 3.2 · Consumir una API de IA

{{< practica num="3.2" tipo="Guiada" duracion="3 h" nivel="2" ra="RA2: a" teo="3.5 3.6" entorno="Python · API REST" entrega="src/cliente_ia.py, env.ejemplo e informes/p3_2-api.md" >}}

{{< teoria "3.2" >}}

#### Objetivo

Consumir un servicio de IA con una API REST, gestionando claves, errores y respuestas no válidas.

#### Desarrollo

{{% steps %}}

1. **Secretos primero.** Descarga {{< descarga "recursos/cliente_ia.py" >}} y {{< descarga "recursos/env.ejemplo" >}}. Copia el ejemplo como `.env`, añade `.env` al `.gitignore` y comprueba con `git status` que no aparece.
2. **Leer el código.** Señala dónde se construye la petición, dónde va la clave, qué hace el bucle de reintentos y por qué la función `validar` no se fía de la respuesta.
3. **Primera llamada.** Configura el `.env` con el servicio que use tu centro (un proveedor en la nube con crédito educativo o el Ollama de la práctica 3.3) y ejecuta `python3 cliente_ia.py datos/incidencias.csv 20`. Anota aciertos, respuestas no válidas y segundos por incidencia.
4. **Errores.** Provoca a propósito un 401 (clave falsa), un error de conexión (URL equivocada) y un tiempo de espera agotado (pon `timeout=0.001`). Haz que el programa muestre un mensaje claro en cada caso.
5. **Coste.** Si la respuesta incluye el campo `usage`, suma los *tokens* de entrada y salida y estima el coste de clasificar las 656 incidencias sin categoría.
6. **Comparar.** Entrena un clasificador TF-IDF con las incidencias etiquetadas y compara aciertos, tiempo y coste con el modelo de lenguaje. ¿Cuándo usarías cada uno?

{{% /steps %}}

#### Lista de comprobación

- [ ] `.env` fuera del repositorio y `env.ejemplo` dentro.
- [ ] Código explicado.
- [ ] Resultados de 20 incidencias.
- [ ] Tres errores tratados con mensajes claros.
- [ ] Coste estimado.
- [ ] Comparación con un clasificador clásico.

---

## Práctica 3.3 · Un modelo de lenguaje local

{{< practica num="3.3" tipo="Guiada" duracion="3 h" nivel="2" ra="RA2: a" teo="3.4 3.5" entorno="Docker · Ollama" entrega="docker-compose.yml e informes/p3_3-modelo-local.md" >}}

{{< teoria "3.3" >}}

#### Objetivo

Ejecutar un modelo de lenguaje abierto en local y compararlo con un servicio en la nube.

#### Desarrollo

{{% steps %}}

1. **Arrancar.** Escribe un `docker-compose.yml` con el servicio `ollama/ollama`, el puerto 11434 publicado solo en `127.0.0.1` y un volumen para los modelos. Arráncalo y descarga un modelo pequeño: `docker compose exec ollama ollama pull qwen3:0.6b`.
2. **Probar.** Haz una pregunta con `curl` a `http://localhost:11434/v1/chat/completions` y mide el tiempo de respuesta y la memoria que usa el contenedor (`docker stats`).
3. **Mismo cliente.** Cambia el `.env` de la práctica 3.2 para que apunte a Ollama, sin clave, y repite la clasificación de 20 incidencias. ¿Ha hecho falta tocar el código?
4. **Tamaños.** Repite con un modelo algo mayor (por ejemplo, uno de 3 o 4 mil millones de parámetros) y haz una tabla con aciertos, respuestas no válidas, segundos por incidencia y memoria.
5. **Licencias.** Busca la licencia de los dos modelos y explica si BiciTuria podría usarlos comercialmente.
6. **Valorar.** Compara el modelo local con el servicio en la nube en calidad, coste, privacidad y mantenimiento.

{{% /steps %}}

#### Lista de comprobación

- [ ] Ollama en Docker con el puerto solo en local.
- [ ] Tiempo y memoria medidos.
- [ ] El mismo cliente funciona cambiando solo el `.env`.
- [ ] Tabla con dos tamaños de modelo.
- [ ] Licencias revisadas.
- [ ] Comparación local y nube.

---

## Práctica 3.4 · Un asistente por intenciones

{{< practica num="3.4" tipo="Guiada" duracion="3 h" nivel="2" ra="RA2: a" teo="3.3" entorno="Python · scikit-learn · espeak-ng" entrega="src/asistente.py, modelo_interaccion.json e informes/p3_4-asistente.md" >}}

{{< teoria "3.4" >}}

#### Objetivo

Construir un asistente con un modelo de interacción como el de los asistentes de voz.

#### Desarrollo

{{% steps %}}

1. **Modelo de interacción.** Descarga {{< descarga "recursos/modelo_interaccion.json" >}} y {{< descarga "recursos/asistente.py" >}}. Identifica las intenciones, sus ejemplos y los huecos con su tipo. Compáralo con la estructura de una *skill* de Alexa en la documentación del Alexa Skills Kit.
2. **Probar.** Ejecuta `python3 asistente.py` y pregunta por las bicis y los anclajes de varias estaciones, la previsión a una hora, ayuda y algo fuera de tema («quiero una pizza»). Anota la intención, la confianza y la respuesta de cada frase.
3. **Huecos.** Escribe nombres de estación con faltas o incompletos («calle flores», «plasa de la seda»). ¿Cuándo los encuentra el extractor y cuándo no? Ajusta el umbral de parecido y explica el compromiso.
4. **Nueva intención.** Añade la intención `Incidencia` («la bici 115 tiene los frenos mal») con un hueco `bici` y la respuesta «Aviso registrado». Pruébala.
5. **Umbral.** Prepara 20 frases de prueba que no estén en los ejemplos, con su intención correcta, y calcula el porcentaje de aciertos con umbrales de 0,3, 0,4 y 0,5. ¿Cuántas se rechazan con cada uno?
6. **Voz.** Ejecuta con `--voz` para oír las respuestas con espeak-ng. Explica qué pieza faltaría para reconocer la voz del usuario y qué opciones locales y en la nube hay.

{{% /steps %}}

#### Lista de comprobación

- [ ] Modelo de interacción comparado con una *skill* de Alexa.
- [ ] Pruebas con intención, confianza y respuesta.
- [ ] Extracción de huecos con faltas analizada.
- [ ] Intención `Incidencia` añadida.
- [ ] Aciertos y rechazos con tres umbrales.
- [ ] Respuesta hablada y pieza de reconocimiento explicada.

---

## Práctica 3.5 · Evaluar plataformas

{{< practica num="3.5" tipo="Análisis" duracion="2 h" nivel="2" ra="RA2: a" teo="3.7 3.8" entorno="Hoja de cálculo · Markdown" entrega="informes/p3_5-evaluacion.md" >}}

{{< teoria "3.5" >}}

#### Objetivo

Elegir una plataforma con una matriz de decisión basada en criterios y pruebas propias.

#### Desarrollo

{{% steps %}}

1. **Caso.** BiciTuria necesita clasificar incidencias y responder preguntas de clientes por el chat de la web. Las incidencias pueden contener nombres y teléfonos.
2. **Opciones.** Elige tres: un servicio en la nube de un gran proveedor, un modelo local con Ollama y un clasificador propio con scikit-learn.
3. **Matriz.** Pondera los criterios del apartado 8 y puntúa cada opción usando las cifras de tus prácticas 3.2 a 3.4.
4. **Privacidad.** Describe qué tratamiento previo harías de las incidencias antes de enviarlas a un tercero.
5. **Decisión.** Escribe la recomendación y en qué caso cambiarías de opción.

{{% /steps %}}

#### Lista de comprobación

- [ ] Tres opciones descritas.
- [ ] Matriz ponderada con cifras propias.
- [ ] Tratamiento de datos personales.
- [ ] Recomendación con condiciones de cambio.

---

## Tarea del proyecto · La plataforma para BiciTuria

{{< practica etiqueta="Proyecto" num="UD03" tipo="Proyecto" duracion="2 h" nivel="2" ra="RA2: a" teo="3.1 3.8" entorno="Markdown" entrega="informes/plataforma.md" >}}

{{< teoria "3.P" >}}

#### Objetivo

Decidir qué plataformas usará BiciTuria para cada servicio de IA.

#### Desarrollo

{{% steps %}}

1. **Servicios.** Lista los servicios de IA del proyecto: predictor de demanda, clasificación de incidencias, asistente de la web y, si lo hay, reconocimiento de voz.
2. **Plataforma.** Asigna a cada uno una plataforma o una solución propia, con su justificación y su coste mensual estimado.
3. **Secretos.** Indica qué claves hacen falta, dónde se guardan y quién puede verlas.
4. **Plan B.** Para cada servicio externo, describe cómo cambiarías de proveedor si sube de precio o cierra.

{{% /steps %}}

#### Lista de comprobación

- [ ] Servicios de IA del proyecto.
- [ ] Plataforma, justificación y coste de cada uno.
- [ ] Gestión de claves.
- [ ] Plan de salida de cada proveedor.
