---
title: "UD08 · Teoría"
weight: 1
bookToc: true
---

# UD08 · Automatización industrial y de negocio

## Resumen del tema

BiciTuria ya predice la demanda, recoge los datos de sus estaciones y tiene una aplicación en marcha. La dirección pregunta ahora lo que pregunta cualquier empresa: ¿qué más podemos **automatizar**?, ¿qué nos va a costar?, ¿cuándo lo recuperamos?, ¿cambia esto nuestro **modelo de negocio**? En esta unidad conoces las **estrategias corporativas** y los **modelos de negocio** de la economía digital, cómo cambia la **relación con los clientes** y la **gestión de los activos**, y evalúas los grandes modelos de automatización: **Industria 4.0**, gestión de procesos (**BPM**), robots de software (**RPA**), **mantenimiento predictivo** y **agentes de IA**, con sus costes, su retorno y sus riesgos.

{{< ra "RA4:a,b,c,d" >}}

> [!TIP]
> **Desde cero.** Automatizar no es poner un robot en cada puesto. Es preguntarse qué tareas se repiten, cuáles se pueden describir con reglas, cuáles necesitan criterio humano y cuánto cuesta cada opción. A veces la mejor automatización es un formulario mejor diseñado; otras, un modelo de IA; y a veces, ninguna.

### Objetivos de aprendizaje

- Identificar las nuevas estrategias corporativas y modelos de negocio.
- Relacionar la forma de tratar a los clientes con la organización de los activos y recursos.
- Describir y evaluar modelos de automatización industrial y de negocio.
- Calcular el retorno de una automatización y valorar su conveniencia y sus riesgos.

---

## 1. Estrategias corporativas y tendencias

La **transformación digital** no consiste en comprar tecnología, sino en cambiar cómo la empresa crea valor usando datos y software. Algunas estrategias habituales:

| Estrategia | En qué consiste | En BiciTuria |
|---|---|---|
| **Orientación a datos** | Decidir con indicadores y modelos, no por intuición | El cuadro de mando de la unidad 7 |
| **Centrada en el cliente** | Diseñar el servicio desde la experiencia del usuario | App con disponibilidad en tiempo real y avisos |
| **Plataforma y ecosistema** | Abrir datos y servicios para que otros construyan encima | API pública de disponibilidad para apps de movilidad |
| **Hiperautomatización** | Combinar BPM, RPA, IA y análisis para automatizar procesos completos | De la incidencia a la orden de taller sin intervención |
| **Sostenibilidad** | Medir y reducir el impacto ambiental como objetivo de negocio | Rutas de reparto más cortas, vehículos eléctricos |
| **Resiliencia** | Prepararse para fallos, ciberataques y cambios bruscos | Copias, planes de continuidad, varios proveedores |

Las tendencias que más están cambiando las estrategias son la **IA generativa** y los **agentes** (apartado 8), la **computación en el borde**, los **gemelos digitales** y la **regulación** europea (Reglamento de IA, NIS2, Ley de Datos), que convierte el cumplimiento en parte de la estrategia.

{{< practicas "8.1" >}}

## 2. Modelos de negocio

Un **{{< g "modelo_negocio" "modelo de negocio" >}}** describe cómo una empresa crea, entrega y cobra valor. El **lienzo de modelo de negocio** (*Business Model Canvas*) lo resume en nueve bloques: segmentos de clientes, propuesta de valor, canales, relación con clientes, fuentes de ingresos, recursos clave, actividades clave, socios clave y estructura de costes.

| Modelo | Cómo gana dinero | Ejemplos |
|---|---|---|
| **Suscripción** | Cuota periódica por el acceso | El abono anual de BiciTuria, plataformas de vídeo |
| **Pago por uso** | Se paga lo que se consume | El viaje ocasional, la nube |
| **Producto como servicio** | En lugar de vender el producto, se vende su uso o su resultado | Movilidad como servicio; motores de avión que se pagan por hora de vuelo |
| **Plataforma** | Pone en contacto a dos o más grupos y cobra una comisión | Aplicaciones de reparto, mercados en línea |
| **Freemium** | Básico gratis y funciones avanzadas de pago | Muchas apps y servicios en la nube |
| **Datos** | Vende o aprovecha datos e información derivada | Informes de movilidad agregados y anónimos para el ayuntamiento |

BiciTuria combina **suscripción** (abonos), **pago por uso** (viajes ocasionales) y podría añadir un modelo de **datos**: vender al ayuntamiento informes de movilidad, siempre con datos agregados y anonimizados, nunca datos personales.

{{< practicas "8.2" >}}

## 3. Clientes y activos

La relación con los clientes ha pasado de **vender un producto** a **mantener una relación**: el cliente paga mientras el servicio le convence, y se va con un clic. Eso cambia cómo se organiza la empresa:

- Un **CRM** (gestión de la relación con clientes) reúne todo lo que se sabe de cada cliente: altas, viajes, incidencias, quejas, contactos.
- La **segmentación** agrupa clientes por comportamiento para tratarlos de forma distinta (unidad 4 de Sistemas de aprendizaje automático).
- La **retención** importa más que la captación: predecir qué abonados van a darse de baja y actuar antes.
- La **atención automatizada** (asistentes, unidad 3) resuelve lo repetitivo y deja a las personas los casos difíciles.

Y como el cliente paga por el **uso**, los **activos** (bicis, estaciones, furgonetas) pasan a ser el centro del negocio: si una bici está averiada, no genera ingresos y además genera quejas. La **gestión de activos** (EAM, *Enterprise Asset Management*) lleva el inventario, el ciclo de vida, el mantenimiento y el coste de cada activo. En BiciTuria hay 720 bicis y 60 estaciones con 1365 anclajes: saber en cada momento dónde está cada bici, en qué estado y cuánto ha costado mantenerla es tan importante como saber cuántos abonados hay.

| Antes | Ahora |
|---|---|
| Vender bicis | Vender viajes |
| El cliente es anónimo tras la compra | Cada viaje deja datos de uso |
| Mantenimiento cuando algo se rompe | Mantenimiento planificado con datos |
| Los activos son un coste | Los activos son la fuente de ingresos |

{{< practicas "8.3" >}}

## 4. Industria 4.0 y automatización industrial

La **{{< g "industria40" "Industria 4.0" >}}** es la cuarta revolución industrial: fábricas en las que máquinas, productos y sistemas de gestión están conectados y se coordinan con datos. Tras la mecanización (vapor), la producción en masa (electricidad) y la automatización (electrónica e informática), llega la **conexión y la inteligencia**.

La automatización industrial se organiza en niveles (la pirámide de la norma ISA-95):

| Nivel | Qué hay | Tiempo de respuesta |
|---|---|---|
| 0 · Proceso | Sensores y actuadores | Milisegundos |
| 1 · Control | Autómatas programables (PLC) | Milisegundos |
| 2 · Supervisión | SCADA, paneles de operador | Segundos |
| 3 · Operaciones | MES: gestión de la producción | Horas |
| 4 · Empresa | ERP: compras, ventas, finanzas | Días |

La Industria 4.0 rompe la rigidez de la pirámide: los datos de los sensores llegan a la nube y a los modelos de IA (IoT industrial, unidad 7), y las decisiones vuelven a la planta. Sus tecnologías: **IoT industrial**, **robótica colaborativa** (robots que trabajan junto a personas), **visión artificial** para el control de calidad, **fabricación aditiva** (impresión 3D), **gemelos digitales**, **realidad aumentada** para el mantenimiento y **analítica** con IA.

Hoy se habla también de **Industria 5.0**, que añade al enfoque tecnológico tres objetivos: centrado en las personas, sostenible y resiliente.

## 5. Gestión de procesos de negocio (BPM)

La **{{< g "bpm" "gestión de procesos de negocio" >}}** (BPM) describe, ejecuta, mide y mejora los procesos de una organización. Su lenguaje es **BPMN 2.0** (*Business Process Model and Notation*), un estándar gráfico que entienden tanto las personas de negocio como los programas:

| Elemento | Forma | Significado |
|---|---|---|
| Evento | Círculo | Algo que ocurre: inicio, fin, un mensaje, un temporizador |
| Tarea | Rectángulo redondeado | Un trabajo: de usuario (lo hace una persona), de script o de servicio (lo hace un programa) |
| Pasarela | Rombo | Una decisión o un punto de unión: exclusiva (una rama), paralela (todas) |
| Flujo | Flecha | El orden de los pasos, con condiciones si sale de una pasarela |
| Calles | Franjas | Quién hace cada tarea (departamento, rol, sistema) |

Un diagrama BPMN se guarda como **XML** (unidad 2) y un **motor de procesos** (Camunda, Flowable, SpiffWorkflow) puede ejecutarlo: lleva la cuenta de en qué paso está cada caso, ejecuta las tareas automáticas y pone en la bandeja de cada persona las que le tocan.

El proceso de gestión de incidencias de BiciTuria: llega una incidencia → se **clasifica** automáticamente → si no se ha podido clasificar, una persona la **clasifica a mano** → si es **urgente** (frenos o la palabra «urgente»), se **bloquea** la bici → se **asigna** al equipo de estaciones o al taller. Ejecutado con SpiffWorkflow sobre las 2500 incidencias del año, tardó 2 segundos: 2068 fueron al taller, 432 al equipo de estaciones y 608 bicis quedaron bloqueadas por seguridad.

{{< animacion titulo="Un proceso BPMN en marcha" alto="270" >}}
nodos:
  - {id: i, x: 40, y: 120, t: "Inicio", forma: circulo, r: 26, c: 1}
  - {id: c, x: 150, y: 120, t: "Clasificar", forma: caja, w: 110, h: 44, c: 2}
  - {id: u, x: 290, y: 120, t: "¿Urgente?", forma: caja, w: 100, h: 44, c: 3}
  - {id: b, x: 430, y: 55, t: "Bloquear bici", forma: caja, w: 120, h: 44, c: 2}
  - {id: a, x: 450, y: 190, t: "Asignar equipo", forma: caja, w: 130, h: 44, c: 2}
  - {id: f, x: 600, y: 190, t: "Fin", forma: circulo, r: 24, c: 1}
  - {id: m, x: 340, y: 250, t: "", forma: texto, w: 620, h: 20}
flechas:
  - {id: f1, de: i, a: c}
  - {id: f2, de: c, a: u}
  - {id: f3, de: u, a: b}
  - {id: f4, de: u, a: a}
  - {id: f5, de: b, a: a}
  - {id: f6, de: a, a: f}
pasos:
  - texto: "Llega una incidencia: «frena muy poco delante». El motor crea un **caso** del proceso."
    mostrar: [i, m]
    resaltar: [i]
    cambiar: {m: "Nuevo caso"}
  - texto: "La tarea de script **Clasificar** asigna la categoría «frenos» con unas reglas."
    mostrar: [c, f1]
    resaltar: [c]
    cambiar: {m: "categoria = frenos"}
  - texto: "La **pasarela exclusiva** evalúa la condición: los frenos son urgentes."
    mostrar: [u, f2]
    resaltar: [u]
    cambiar: {m: "urgente = sí"}
  - texto: "Se **bloquea la bici** para que nadie la coja y se **asigna** al taller. El caso termina con la orden creada."
    mostrar: [b, a, f, f3, f4, f5, f6]
    resaltar: [b, a]
    cambiar: {m: "Bici bloqueada · equipo = taller"}
{{< /animacion >}}

> [!TIP]
> **Dibuja el proceso con quien lo hace cada día.** Siempre aparece un paso que no estaba en ningún documento.

{{< practicas "8.5" >}}

## 6. Robots de software (RPA)

La **{{< g "rpa" "automatización robótica de procesos" >}}** (RPA) usa **robots de software** que manejan las aplicaciones como lo haría una persona: abren pantallas, rellenan formularios, copian datos de un sitio a otro y pulsan botones. No hay robots físicos: es un programa que controla el navegador o el escritorio.

La RPA tiene sentido cuando la tarea es **repetitiva, con reglas claras, con mucho volumen** y la aplicación **no tiene API**: una aplicación antigua, el portal de un proveedor, una hoja de cálculo que se rellena a mano. Herramientas comerciales: UiPath, Microsoft Power Automate, Automation Anywhere; en código, se puede hacer con **Playwright** o Selenium.

En BiciTuria, el taller externo tiene un portal antiguo en el que hay que dar de alta cada orden a mano. Un robot con Playwright lee las incidencias urgentes y rellena el formulario de cada una:

```python
pag.get_by_label("Bici").fill(f["bici"])
pag.get_by_label("Avería").select_option(categoria(f))
pag.get_by_label("Prioridad").select_option("urgente")
pag.get_by_role("button", name="Crear orden").click()
expect(pag.get_by_role("status")).to_contain_text(f["bici"])     # comprobar, no suponer
```

Diez órdenes en unos dos segundos. Tres buenas prácticas: localizar los campos por su **etiqueta** o su **papel** (no por posiciones de la pantalla), **comprobar** que cada paso ha funcionado y **seguir** con la siguiente fila si una falla, dejando constancia.

La RPA es frágil: si el portal cambia una etiqueta, el robot se rompe. Es una solución **puente** mientras no exista una integración mejor (una API), y necesita mantenimiento y un responsable. Y el robot actúa con unas credenciales: tienen que ser propias del robot, con los permisos mínimos y guardadas como cualquier secreto.

{{< practicas "8.6" >}}

## 7. Mantenimiento predictivo

Hay tres formas de mantener los activos:

| Estrategia | Cuándo se actúa | Ventaja | Inconveniente |
|---|---|---|---|
| **Correctivo** | Cuando se rompe | No se gasta antes de tiempo | Paradas imprevistas, urgencias caras, mal servicio |
| **Preventivo** | Según un calendario fijo | Planificable | Se cambian piezas que aún servían |
| **{{< g "mantenimiento_predictivo" "Predictivo" >}}** | Cuando los datos indican que va a fallar | Se aprovecha la vida útil y se evita la avería | Necesita sensores, datos y modelos |

Los sensores de las estaciones de BiciTuria funcionan con batería. Ajustando una recta a la batería de cada sensor con los datos de enero a junio, la previsión para el 31 de diciembre falló de media en **0,19 puntos**: las baterías bajan unos **2,5 puntos al mes** y llegarán al 50 % a mediados de **agosto de 2027**. (En los datos sintéticos todas se descargan igual; en una red real, la temperatura, la antigüedad o el uso harían que cada una tuviera su ritmo, y por eso merece la pena un modelo por sensor.)

Con 300 estaciones, cambiar todas las baterías cada 12 meses (preventivo) supone 300 cambios al año; cambiarlas cuando lleguen al 50 %, unos 20 meses (predictivo), supone 180 cambios al año, agrupados en las rutas que ya hace el equipo. Y se evitan los fallos por sorpresa del correctivo, que obligan a desplazamientos urgentes y dejan la estación sin datos.

Antes de construir un modelo predictivo hay que comprobar que **hay señal**. En los datos de BiciTuria, los kilómetros recorridos por cada bici no se relacionan con sus incidencias (correlación de 0,02): un modelo que predijera averías por kilómetros no funcionaría, por bien programado que estuviera.

{{< practicas "8.7" >}}

## 8. Agentes de IA

Un **agente de IA** es un sistema basado en un modelo de lenguaje que recibe un **objetivo**, decide los pasos y usa **herramientas** (APIs, bases de datos, el navegador, otros programas) para conseguirlo, revisando el resultado de cada paso. Es la evolución de la RPA y de los asistentes: donde la RPA sigue un guion fijo, el agente **planifica**.

Un agente de atención al cliente de BiciTuria podría recibir «me han cobrado dos veces el viaje de ayer», consultar los viajes del usuario, comprobar el cobro duplicado, iniciar la devolución y responder. Se conecta con las herramientas mediante protocolos como el **Model Context Protocol** (MCP).

Sus riesgos son nuevos: puede **equivocarse con seguridad** y actuar sobre esa equivocación, puede ser manipulado con instrucciones escondidas en los datos que lee (**inyección de instrucciones**) y es difícil de auditar. Por eso se le dan los **permisos mínimos**, las acciones irreversibles (devolver dinero, borrar) requieren **aprobación humana**, se registra todo lo que hace y se empieza por tareas de bajo riesgo.

{{< ilustra id="ud08-agente" alt="El ciclo de un agente de IA: piensa el siguiente paso, usa una herramienta, mira el resultado y repite hasta terminar. Para las acciones delicadas pide permiso a una persona." pie="Pensar, usar, mirar y repetir; lo delicado, con permiso." >}}

## 9. Retorno de la inversión, conveniencia y riesgos

El **retorno de la inversión** (ROI) compara lo que se gana con lo que cuesta:

> ROI = (beneficio − coste) / coste

Para el robot del portal del taller: dar de alta a mano las 2500 incidencias del año lleva unos 3 minutos cada una, 125 horas al año; a 20 € la hora son **2500 €** al año. Desarrollar el robot cuesta 40 horas a 30 € (1200 €) y mantenerlo, unos 300 € al año: **1500 €** el primer año. ROI del primer año: (2500 − 1500) / 1500 = **67 %**; el **plazo de recuperación**, unos 7 meses. Los años siguientes, con solo el mantenimiento, el ahorro es mucho mayor. Si el taller publicara una API, el robot dejaría de tener sentido.

No todo beneficio es dinero: menos errores, respuesta más rápida, personas dedicadas a tareas de más valor, mejor servicio. Y no todo coste es la inversión inicial: mantenimiento, formación, licencias, riesgos.

| Modelo | Conviene cuando | No conviene cuando |
|---|---|---|
| BPM | El proceso cruza departamentos y hay que controlarlo y medirlo | El proceso cambia cada semana o es trivial |
| RPA | Tarea repetitiva, con reglas y sin API | Existe una API o la pantalla cambia a menudo |
| IA predictiva | Hay datos con señal y el error tiene un coste medible | No hay datos o no hay señal |
| Agentes de IA | Tareas variadas con herramientas bien definidas y supervisión | Acciones irreversibles sin control humano |
| Industria 4.0 | Producción física con datos de máquinas y margen de mejora | Volumen pequeño que no amortiza la inversión |

Riesgos comunes: **automatizar un proceso malo** (lo hace más rápido, pero sigue siendo malo; primero hay que mejorarlo), la **dependencia** de un proveedor, la **pérdida de conocimiento** cuando nadie sabe ya hacer la tarea a mano, la **seguridad** de los robots y agentes con credenciales, el **impacto en las personas** (formación y recolocación, no solo recorte) y el **cumplimiento** (RGPD, Reglamento de IA). La pregunta final no es «¿se puede automatizar?», sino «¿conviene, para conseguir qué resultado y con qué riesgos?».

{{< practicas "8.9" >}}

## Autoevaluación

{{< quiz >}}
- q: "BiciTuria vende abonos anuales y viajes sueltos. ¿Qué modelos de negocio combina?"
  options: ["Plataforma y freemium", "Suscripción y pago por uso", "Datos y publicidad", "Venta de producto"]
  answer: 1
  explain: "Abono = suscripción; viaje suelto = pago por uso."
- q: "¿Por qué la gestión de activos gana importancia cuando el cliente paga por el uso?"
  options: ["Porque los activos ya no importan", "Porque un activo averiado deja de generar ingresos y genera quejas", "Porque hay menos activos", "Porque lo exige el ERP"]
  answer: 1
  explain: "Los activos pasan a ser la fuente de ingresos."
- q: "¿Qué forma tiene una pasarela en BPMN?"
  options: ["Círculo", "Rectángulo redondeado", "Rombo", "Franja"]
  answer: 2
  explain: "Las pasarelas deciden o unen ramas."
- q: "¿Cuándo tiene sentido un robot de software (RPA)?"
  options: ["Cuando la aplicación tiene una buena API", "Cuando la tarea es repetitiva, con reglas claras y la aplicación no tiene API", "Cuando la tarea necesita mucho criterio", "Siempre"]
  answer: 1
  explain: "Es una solución puente y frágil."
- q: "Las baterías bajan 2,5 puntos al mes. ¿Qué hace el mantenimiento predictivo?"
  options: ["Cambiarlas cuando se agoten", "Cambiarlas cada 12 meses", "Cambiarlas cuando los datos indican que van a llegar al umbral, agrupando los cambios en las rutas", "No cambiarlas"]
  answer: 2
  explain: "Aprovecha la vida útil y evita las averías por sorpresa."
- q: "Un robot cuesta 1500 € el primer año y ahorra 2500 €. ¿Cuál es el ROI?"
  options: ["40 %", "67 %", "167 %", "1000 %"]
  answer: 1
  explain: "(2500 − 1500) / 1500 = 0,67."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud08-automatizacion/ud08-juego/): quiz, parejas y caza de errores.
