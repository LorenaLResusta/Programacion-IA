---
title: "UD07 · Teoría"
weight: 1
bookToc: true
---

# UD07 · Convergencia tecnológica

## Resumen del tema

Una estación de BiciTuria es hoy mucho más que unos anclajes: tiene sensores que cuentan las bicis, una pantalla, un altavoz que avisa por voz, una cámara que detecta bicis mal ancladas y una conexión permanente con un servidor en la nube donde la IA decide cuándo mandar la furgoneta de reparto. Voz, datos, sonido e imagen viajan por la **misma red** y se tratan en la **misma plataforma**: eso es la **convergencia tecnológica**. En esta unidad analizas sus ventajas, conoces el **internet de las cosas**, la **nube** y las **cadenas de bloques**, valoras los riesgos de **seguridad** de un sistema tan conectado y usas los datos para **tomar decisiones**.

{{< ra "RA3:a,b,c,d,e" >}}

> [!TIP]
> **Desde cero.** Antes, cada servicio tenía su propio aparato y su propia red: el teléfono para la voz, la tele para la imagen, el ordenador para los datos. Hoy el móvil lo hace todo por internet. Con las máquinas pasa lo mismo: la estación de bicis, la farola o la depuradora hablan por la misma red y sus datos acaban en el mismo sitio, donde se pueden cruzar y aprovechar.

### Objetivos de aprendizaje

- Identificar la convergencia de voz, datos, sonido e imagen en un sistema con IA.
- Analizar las ventajas de unificar procesos y servicios.
- Describir los sistemas de la convergencia: internet de las cosas, nube y cadenas de bloques.
- Valorar los riesgos de seguridad de los sistemas convergentes y sus medidas.
- Analizar cómo se toman decisiones a partir de los datos.

---

## 1. Qué es la convergencia tecnológica

La **{{< g "convergencia" "convergencia tecnológica" >}}** es la integración en una sola infraestructura de servicios que antes iban separados: **voz, datos, sonido e imagen** se convierten en datos digitales que viajan por redes IP y se procesan en las mismas plataformas.

En la estación de BiciTuria:

| Medio | Origen | Qué hace la IA |
|---|---|---|
| Datos | Sensores de anclajes, batería, temperatura | Prever la demanda, detectar averías |
| Voz | Altavoz y micrófono de la estación | Responder preguntas, avisar de incidencias (unidad 3) |
| Sonido | Micrófono | Detectar golpes o actos vandálicos |
| Imagen | Cámara | Detectar bicis mal ancladas o estaciones bloqueadas |

La convergencia no es solo técnica. También converge la **organización**: el equipo de reparto, el de mantenimiento y el de atención al cliente trabajan sobre los mismos datos en lugar de cada uno con su sistema.

{{< practicas "7.1" >}}

## 2. Ventajas de unificar procesos y servicios

| Ventaja | En BiciTuria |
|---|---|
| **Menos costes** | Una red y una plataforma en lugar de cuatro |
| **Datos cruzados** | Unir ocupación, tiempo, incidencias y viajes permite prever mejor y entender por qué falla algo |
| **Automatización** | Un sensor que detecta la estación vacía puede generar sola la orden de reparto |
| **Tiempo real** | Las decisiones se toman con los datos de ahora, no con el informe del mes pasado |
| **Mejor servicio** | El usuario ve en la app las bicis disponibles y recibe avisos |
| **Escalabilidad** | Añadir una estación es conectar un aparato más |

También tiene inconvenientes: **dependencia** de la red y de la plataforma (si cae, cae todo), una **superficie de ataque** mucho mayor y más **datos personales** concentrados. El apartado 7 trata los riesgos.

{{< practicas "7.2" >}}

## 3. El internet de las cosas

El **{{< g "iot" "internet de las cosas" >}}** (IoT) conecta objetos físicos con sensores y actuadores a internet. Una arquitectura IoT típica tiene cuatro capas:

1. **Dispositivos**: sensores (miden) y actuadores (actúan), con un microcontrolador como un ESP32 o un pequeño ordenador como una Raspberry Pi.
2. **Conectividad**: wifi, Bluetooth, Zigbee, LoRaWAN (largo alcance y poco consumo), NB-IoT o 5G.
3. **Pasarela y plataforma**: reciben los mensajes, los validan y los guardan.
4. **Aplicaciones**: cuadros de mando, modelos de IA, avisos.

El protocolo más usado para los mensajes es **{{< g "mqtt" "MQTT" >}}**, ligero y pensado para redes poco fiables. Funciona con el modelo **publicar y suscribir**: los dispositivos **publican** mensajes en un **tema** (`bicituria/estacion/7/ocupacion`) y los programas interesados se **suscriben** a los temas que necesitan; en medio, un **broker** (como Mosquitto) recibe y reparte. Los temas admiten comodines: `bicituria/estacion/+/ocupacion` recibe la ocupación de todas las estaciones.

MQTT ofrece tres niveles de **calidad de servicio** (QoS): 0 (como mucho una vez), 1 (al menos una vez) y 2 (exactamente una vez). Las lecturas de ocupación usan QoS 1: perder una es peor que recibirla dos veces, y el recolector descarta los duplicados con una clave primaria (estación y hora).

Al reproducir 48 horas de datos de 10 estaciones, el recolector recibió las 480 lecturas, las validó, las guardó en SQLite y generó 72 avisos: 24 de estación vacía y 48 de estación llena.

{{< animacion titulo="Publicar y suscribir" alto="260" >}}
nodos:
  - {id: s1, x: 80, y: 60, t: "Estación 1", forma: pc, w: 100, h: 50, c: 1}
  - {id: s2, x: 80, y: 180, t: "Estación 7", forma: pc, w: 100, h: 50, c: 1}
  - {id: b, x: 300, y: 120, t: "Broker MQTT", forma: caja, w: 130, h: 50, c: 3}
  - {id: r, x: 520, y: 60, t: "Recolector", forma: caja, w: 120, h: 44, c: 2}
  - {id: p, x: 520, y: 180, t: "Panel de reparto", forma: caja, w: 140, h: 44, c: 2}
  - {id: m, x: 310, y: 245, t: "", forma: texto, w: 600, h: 20}
flechas:
  - {id: f1, de: s1, a: b}
  - {id: f2, de: s2, a: b}
  - {id: f3, de: b, a: r}
  - {id: f4, de: b, a: p}
pasos:
  - texto: "El **recolector** y el **panel de reparto** se suscriben al tema `bicituria/estacion/+/ocupacion`."
    mostrar: [b, r, p, f3, f4, m]
    cambiar: {m: "Suscribirse a un tema"}
  - texto: "Cada estación **publica** su lectura en su tema. No sabe quién la va a leer."
    mostrar: [s1, s2, f1, f2]
    viaje: [{de: s1, a: b, t: "7 bicis", c: 1}, {de: s2, a: b, t: "0 bicis", c: 1}]
    cambiar: {m: "Publicar"}
  - texto: "El **broker** reparte cada mensaje a todos los suscriptores del tema."
    resaltar: [b]
    viaje: [{de: b, a: r, t: "lecturas", c: 2}, {de: b, a: p, t: "lecturas", c: 2}]
    cambiar: {m: "Repartir"}
  - texto: "El panel ve que la estación 7 está **vacía** y propone una orden de reparto. Añadir otro programa es tan fácil como suscribirlo."
    resaltar: [p]
    cambiar: {m: "Estación 7 vacía: enviar furgoneta"}
{{< /animacion >}}

{{< practicas "7.3" >}}

## 4. La nube

La **{{< g "nube" "computación en la nube" >}}** ofrece recursos informáticos por internet, bajo demanda y pagando por uso. Se distinguen tres modelos de servicio:

| Modelo | Qué te dan | Qué gestionas tú | Ejemplo en BiciTuria |
|---|---|---|---|
| **IaaS** (infraestructura) | Máquinas virtuales, redes, discos | Sistema operativo, aplicaciones, datos | Una máquina virtual con el broker MQTT |
| **PaaS** (plataforma) | Entorno para ejecutar aplicaciones o servicios gestionados | Tu código y tus datos | El servicio de predicción en un servicio de contenedores; la base de datos gestionada |
| **SaaS** (software) | Una aplicación completa | Solo su uso y tus datos | El correo, el CRM de atención al cliente |

Los proveedores se organizan en **regiones** (zonas geográficas, como `eu-south-2` en España) con varias **zonas de disponibilidad** para tolerar fallos. Para el IoT ofrecen servicios específicos, como AWS IoT Core o Azure IoT Hub, que hacen de broker MQTT gestionado.

Un esquema habitual para los datos IoT: el recolector guarda las lecturas y las sube cada día a un **almacenamiento de objetos** (S3 en AWS, Blob Storage en Azure) como ficheros JSONL comprimidos, en carpetas por fecha (`fecha=2026-01-01/`). Así se guardan años de datos a bajo coste y se analizan después con herramientas de *big data*. Cada día de 10 estaciones ocupa unos 1,7 KB comprimido.

Además de la nube pública, existen la **nube privada** (en los servidores propios), la **híbrida** y el **edge** o computación en el borde: procesar en la propia estación lo que necesita respuesta inmediata o no debe salir de allí, como las imágenes de la cámara.

{{< practicas "7.4" >}}

## 5. Cadenas de bloques

Una **{{< g "blockchain" "cadena de bloques" >}}** (*blockchain*) es un registro de operaciones repartido entre muchos participantes en el que lo escrito **no se puede modificar** sin que se note. Cada bloque contiene:

- unas **operaciones** (transacciones, registros);
- la **{{< g "hash" "huella" >}}** (*hash*) del bloque anterior, calculada con una función como SHA-256;
- un **nonce**, un número que se ajusta para cumplir la regla de consenso.

Como cada bloque incluye la huella del anterior, cambiar un bloque antiguo cambia su huella y rompe el enlace con todos los siguientes. En la **prueba de trabajo** (la de Bitcoin), cada bloque solo es válido si su huella empieza por un número de ceros, y encontrar el nonce que lo consigue exige mucho cálculo; rehacer la cadena para falsificarla costaría más que lo que se podría ganar.

Con una cadena mínima en Python para el registro de reparaciones de las bicis, encontrar cada bloque con 4 ceros hexadecimales exigió probar entre 20 000 y 97 000 nonces (unas décimas de segundo); con 5 ceros, de media unos 760 000 (2 segundos). Cada cero más multiplica el trabajo por 16. Al cambiar una reparación del bloque 1, la validación señaló el bloque 1 como incorrecto.

| Mecanismo de consenso | Cómo funciona | Consumo |
|---|---|---|
| Prueba de trabajo | Gana quien encuentra antes el nonce | Muy alto |
| Prueba de participación | Validan quienes depositan una garantía | Bajo |
| Autoridad (cadenas privadas) | Validan participantes conocidos | Muy bajo |

Los **contratos inteligentes** son programas guardados en la cadena que se ejecutan solos cuando se cumplen unas condiciones (Ethereum). Para BiciTuria, una cadena de bloques **privada** compartida con los talleres podría registrar las reparaciones de cada bici de forma que nadie pudiera borrarlas, útil en caso de accidente o de reclamación. Pero conviene preguntarse siempre si hace falta: si todos los participantes confían en una misma entidad, una base de datos con registro de auditoría es más sencilla, más rápida y más barata.

{{< ilustra id="ud07-cadena" alt="Tres bloques encadenados. Cada bloque guarda la huella del anterior. Si alguien cambia el bloque 2, su huella deja de coincidir con la que guarda el 3 y se nota." pie="Cambiar un bloque rompe la huella que guarda el siguiente." >}}

{{< practicas "7.5" >}}

## 6. Gemelos digitales y sistemas convergentes

Un **{{< g "gemelo_digital" "gemelo digital" >}}** es una réplica virtual de un sistema físico que se mantiene sincronizada con él mediante los datos de los sensores. El gemelo de la red de BiciTuria tendría el estado de cada estación y cada bici en tiempo real, y permitiría **simular** decisiones antes de tomarlas: ¿qué pasa si se cierra la estación de la Universidad por obras?, ¿cuántas furgonetas hacen falta en Fallas?

El gemelo digital es el ejemplo más completo de convergencia: necesita **IoT** (datos de los sensores), **nube** (almacenamiento y cálculo), **IA** (predicción y optimización) y, a veces, **cadena de bloques** (trazabilidad). Se usa en fábricas, redes eléctricas, ciudades inteligentes y hospitales.

{{< ilustra id="ud07-gemelo" alt="Un gemelo digital: la estación real manda datos de sus sensores a una copia en el ordenador. En la copia se prueban cambios sin riesgo y los que funcionan se aplican a la real." pie="Se prueba en la copia y se aplica en la real." >}}

{{< practicas "7.6" >}}

## 7. Seguridad en la convergencia

Cuantos más aparatos conectados, más puertas de entrada. Muchos dispositivos IoT tienen poca capacidad de cálculo, se instalan en la calle y se actualizan poco: son el eslabón débil.

| Riesgo | Ejemplo | Medida |
|---|---|---|
| Acceso sin autenticar | Cualquiera publica lecturas falsas en el broker | Usuarios y contraseñas o certificados por dispositivo; `allow_anonymous false` |
| Exceso de permisos | Un sensor comprometido lee todos los temas | Listas de control de acceso (ACL) por tema |
| Tráfico en claro | Las contraseñas viajan sin cifrar | TLS en el puerto 8883 |
| Datos manipulados | Mensajes con valores imposibles | Validar cada mensaje (unidad 2) y comprobar que el tema coincide con el dispositivo |
| Dispositivos sin actualizar | Firmware con vulnerabilidades conocidas | Actualizaciones remotas firmadas; inventario de dispositivos |
| Credenciales por defecto | La cámara con la contraseña de fábrica | Cambiarlas en la instalación; el Reglamento de ciberresiliencia lo exige a los fabricantes |
| Ataques físicos | Abrir la caja de la estación | Cajas cerradas, detección de apertura |
| Privacidad | Las cámaras graban a los usuarios | Procesar en el borde, no guardar imágenes, informar (RGPD) |

En el laboratorio, el broker Mosquitto configurado sin acceso anónimo, con contraseñas, ACL y TLS rechazó las conexiones anónimas y las que no usaban TLS, aceptó las del sensor y del recolector con sus claves, y negó con «Not authorized» que el recolector publicara un mensaje, porque su ACL solo le permite leer.

La **norma IEC 62443** trata la seguridad de los sistemas industriales, y la **directiva NIS2** y el **Reglamento de ciberresiliencia** obligan a gestionar los riesgos de los servicios esenciales y de los productos con elementos digitales.

{{< practicas "7.7" >}}

## 8. Decisiones basadas en datos

La convergencia tiene sentido si los datos ayudan a **decidir mejor**. Un **cuadro de mando** resume los **indicadores** clave (KPI) para que quien decide los vea de un vistazo. Con un año de lecturas de 10 estaciones:

| Indicador | Valor | Decisión que sugiere |
|---|---|---|
| Horas con alguna estación vacía | 8,1 % | Objetivo para el servicio: bajar del 5 % |
| Estaciones que más se vacían | Las dos de 15 anclajes (12,1 % y 10,9 %) | Ampliarlas o priorizarlas en el reparto |
| Hora con más estaciones vacías | 11:00 (9,7 %) | Ruta de reparto a primera hora de la mañana |
| Hora con más estaciones llenas | 19:00 | Retirar bicis por la tarde |
| Descarga de las baterías de los sensores | 2,5 puntos al mes | Plan de sustitución en unos 7 meses, antes de que fallen |

Para decidir con datos hay que **definir bien el indicador** (¿«vacía» es 0 bicis o menos de 2?), comprobar la **calidad** de los datos, distinguir **correlación de causa** y medir el efecto de la decisión después de tomarla. Los modelos de IA aportan la parte **predictiva** (qué va a pasar) y la **prescriptiva** (qué conviene hacer), pero la decisión y la responsabilidad siguen siendo de las personas.

{{< practicas "7.8" >}}

## Autoevaluación

{{< quiz >}}
- q: "¿Qué es la convergencia tecnológica?"
  options: ["Usar un solo lenguaje de programación", "Integrar voz, datos, sonido e imagen en una misma infraestructura y plataforma", "Comprar todo al mismo proveedor", "Eliminar la nube"]
  answer: 1
  explain: "Servicios que antes iban separados viajan y se tratan juntos."
- q: "En MQTT, ¿qué hace el broker?"
  options: ["Mide la temperatura", "Recibe los mensajes publicados y los reparte a los suscriptores de cada tema", "Entrena el modelo", "Cifra el disco"]
  answer: 1
  explain: "Publicadores y suscriptores no se conocen."
- q: "Una máquina virtual en la que instalas tu broker es un servicio…"
  options: ["SaaS", "PaaS", "IaaS", "Edge"]
  answer: 2
  explain: "Te dan la infraestructura y tú gestionas el resto."
- q: "¿Por qué no se puede cambiar un bloque antiguo sin que se note?"
  options: ["Porque está cifrado", "Porque cada bloque guarda la huella del anterior y cambiar uno rompe la cadena", "Porque se borra solo", "Porque lo prohíbe la ley"]
  answer: 1
  explain: "La validación detectó el bloque manipulado."
- q: "¿Qué medida impide que un sensor comprometido lea los mensajes de los demás?"
  options: ["TLS", "Una lista de control de acceso por tema", "Más ancho de banda", "QoS 2"]
  answer: 1
  explain: "TLS cifra el canal, pero no limita qué temas puede usar cada usuario."
- q: "Las estaciones de 15 anclajes son las que más se vacían. ¿Qué es una decisión basada en datos?"
  options: ["Cerrarlas sin más", "Ampliarlas o priorizarlas en el reparto y medir después si baja el indicador", "Ignorar el dato", "Cambiar de color las bicis"]
  answer: 1
  explain: "Decidir y medir el efecto."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud07-convergencia/ud07-juego/): quiz, parejas y caza de errores.
