---
title: "UD07 · Prácticas"
weight: 2
bookToc: true
---

# UD07 · Prácticas

{{< ra "RA3:a,b,c,d,e" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [7.1 Sensores con MQTT](#práctica-71--sensores-con-mqtt) | Guiada | ●●○ | 3,5 | RA3: b, c |
| [7.2 De los sensores a la nube](#práctica-72--de-los-sensores-a-la-nube) | Guiada | ●●○ | 3 | RA3: a, b, c |
| [7.3 Una cadena de bloques](#práctica-73--una-cadena-de-bloques) | Guiada | ●●○ | 3 | RA3: c, d |
| [7.4 Seguridad de la red IoT](#práctica-74--seguridad-de-la-red-iot) | Guiada | ●●● | 3,5 | RA3: d |
| [7.5 Un cuadro de mando para decidir](#práctica-75--un-cuadro-de-mando-para-decidir) | Análisis | ●●○ | 3 | RA3: a, e |
| [Tarea del proyecto · La estación conectada](#tarea-del-proyecto--la-estación-conectada) | Proyecto | ●●○ | 2 | RA3: a, b, c, d, e |
| **Total** | | | **18 h** | |

---

## Práctica 7.1 · Sensores con MQTT

{{< practica num="7.1" tipo="Guiada" duracion="3,5 h" nivel="2" ra="RA3: b, c" teo="7.1 7.3" entorno="Docker · Mosquitto · Python · paho-mqtt" entrega="iot/sensores.py, iot/recolector.py e informes/p7_1-mqtt.md" >}}

{{< teoria "7.1" >}}

#### Objetivo

Montar una red IoT simulada con un broker MQTT, sensores que publican y un recolector que valida y guarda.

#### Desarrollo

{{% steps %}}

1. **Broker.** Arranca un Mosquitto de pruebas en Docker con un fichero de configuración que escuche en `127.0.0.1:1883` y permita el acceso anónimo (`listener 1883` y `allow_anonymous true`). Solo para esta práctica: en la 7.4 lo cerrarás.
2. **Recolector.** Descarga {{< descarga "recursos/recolector.py" >}}, instala `paho-mqtt` y arráncalo. Explica qué hacen `al_conectar`, `al_recibir` y la función `valida`.
3. **Sensores.** Descarga {{< descarga "recursos/sensores.py" >}} y reproduce 48 horas: `python3 sensores.py --horas 48`. Comprueba que el recolector recibe 480 lecturas, sin errores, y genera 72 avisos.
4. **Consultar.** Consulta `lecturas.db` con SQLite: lecturas por estación, horas con la estación vacía y batería media.
5. **Errores.** Publica a mano, con un pequeño programa, un mensaje con JSON roto, otro con bicis negativas y otro en el tema de la estación 3 con `"estacion": 5`. Comprueba que el recolector los cuenta como erróneos.
6. **QoS.** Para el recolector, publica 10 lecturas con QoS 1 y vuelve a arrancarlo con `clean_session` desactivado y el mismo identificador. ¿Recibe las que se perdió? Repite con QoS 0 y compara.

{{% /steps %}}

#### Lista de comprobación

- [ ] Broker de pruebas en marcha.
- [ ] Recolector explicado.
- [ ] 480 lecturas y 72 avisos.
- [ ] Consultas en SQLite.
- [ ] Tres mensajes erróneos rechazados.
- [ ] Comportamiento de QoS 0 y 1 comparado.

---

## Práctica 7.2 · De los sensores a la nube

{{< practica num="7.2" tipo="Guiada" duracion="3 h" nivel="2" ra="RA3: a, b, c" teo="7.2 7.4" entorno="AWS Academy · S3 · boto3" entrega="iot/subir_nube.py e informes/p7_2-nube.md" >}}

{{< teoria "7.2" >}}

#### Objetivo

Llevar los datos de los sensores a un almacenamiento en la nube y valorar los modelos de servicio.

#### Desarrollo

{{% steps %}}

1. **Credenciales.** Inicia el Learner Lab de AWS Academy y copia las credenciales temporales de «AWS Details» en `~/.aws/credentials`. Nunca en el código ni en el repositorio.
2. **Cubo.** Crea un cubo S3 en `us-east-1` con el acceso público bloqueado y el cifrado activado.
3. **Subir.** Descarga {{< descarga "recursos/subir_nube.py" >}} y sube las lecturas de la práctica 7.1: `python3 subir_nube.py --cubo NOMBRE`. Comprueba en la consola que hay un fichero por día en carpetas `fecha=…` y que están cifrados.
4. **Sin nube.** Si no tienes acceso a AWS, repite la subida contra un S3 local: instala `moto[server]`, arranca `moto_server -p 5055` y usa `--endpoint http://127.0.0.1:5055` con credenciales inventadas.
5. **Leer.** Descarga uno de los ficheros desde Python y calcula la ocupación media de ese día sin descomprimirlo en disco.
6. **Modelos.** Clasifica en IaaS, PaaS o SaaS cada pieza de BiciTuria (broker, recolector, almacenamiento, servicio de predicción, correo, CRM) y explica qué cambiaría si el broker fuera un servicio gestionado como AWS IoT Core.
7. **Coste.** Calcula con la calculadora de precios del proveedor cuánto costaría guardar cinco años de lecturas de 300 estaciones.

{{% /steps %}}

#### Lista de comprobación

- [ ] Credenciales fuera del código.
- [ ] Cubo privado y cifrado.
- [ ] Lecturas subidas por día.
- [ ] Alternativa local probada o explicada.
- [ ] Lectura de un fichero en memoria.
- [ ] Piezas clasificadas por modelo de servicio.
- [ ] Coste a cinco años.

---

## Práctica 7.3 · Una cadena de bloques

{{< practica num="7.3" tipo="Guiada" duracion="3 h" nivel="2" ra="RA3: c, d" teo="7.5 7.6" entorno="Python" entrega="src/cadena.py e informes/p7_3-cadena.md" >}}

{{< teoria "7.3" >}}

#### Objetivo

Entender cómo una cadena de bloques garantiza que el registro no se ha manipulado.

#### Desarrollo

{{% steps %}}

1. **Ejecutar.** Descarga {{< descarga "recursos/cadena.py" >}} y ejecútalo. Explica qué contiene cada bloque, qué hace `minar` y por qué `valida` detecta el bloque manipulado.
2. **Huellas.** Calcula la huella SHA-256 de «BiciTuria» y de «bicituria». ¿Cuántos caracteres cambian? ¿Por qué es importante para la cadena?
3. **Dificultad.** Mide el número medio de nonces y el tiempo por bloque con dificultad 3, 4 y 5. Comprueba que cada cero multiplica el trabajo por unos 16.
4. **Falsificar.** Manipula el bloque 1 y vuelve a minar ese bloque y todos los siguientes. ¿La cadena vuelve a ser válida? ¿Qué impediría hacerlo en una red real con muchos participantes?
5. **Persistir.** Guarda la cadena en un fichero JSON y escribe una función que la cargue y la valide.
6. **Valorar.** Compara la cadena con una tabla de base de datos con registro de auditoría para el registro de reparaciones de BiciTuria: ventajas, inconvenientes y cuándo elegirías cada una.

{{% /steps %}}

#### Lista de comprobación

- [ ] Bloques, minado y validación explicados.
- [ ] Efecto avalancha de la huella.
- [ ] Tabla de dificultad y tiempo.
- [ ] Falsificación y su límite explicados.
- [ ] Cadena guardada y validada.
- [ ] Comparación con una base de datos.

---

## Práctica 7.4 · Seguridad de la red IoT

{{< practica num="7.4" tipo="Guiada" duracion="3,5 h" nivel="3" ra="RA3: d" teo="7.7" entorno="Docker · Mosquitto · OpenSSL" entrega="iot/mosquitto/ e informes/p7_4-seguridad.md" >}}

{{< teoria "7.4" >}}

#### Objetivo

Proteger el broker MQTT con autenticación, permisos por tema y cifrado, y comprobar que funciona.

#### Desarrollo

{{% steps %}}

1. **Atacar primero.** Con el broker abierto de la práctica 7.1, demuestra desde otro programa que cualquiera puede leer todas las lecturas y publicar una falsa que el recolector acepta como buena.
2. **Preparar.** Descarga [mosquitto.zip](/recursos/mosquitto.zip) y descomprímelo en `iot/mosquitto/`. Lee {{< descarga "recursos/mosquitto/config/mosquitto.conf" >}} y {{< descarga "recursos/mosquitto/config/acl" >}} y explica cada línea.
3. **Certificados y claves.** Ejecuta `preparar.sh`, que crea una autoridad de certificación propia, el certificado del broker y las claves de los usuarios `sensores` y `recolector`. Arranca con `docker compose up -d`.
4. **Comprobar.** Verifica estos cinco casos y anota el resultado de cada uno: conexión anónima, conexión sin TLS, sensor con su clave y TLS, recolector con su clave y TLS, y recolector intentando publicar (con MQTT 5 la respuesta es «Not authorized»).
5. **Por dispositivo.** Cambia la ACL para que cada estación tenga su usuario y solo pueda publicar en su propio tema (pista: el patrón `%u` en las ACL de Mosquitto). Pruébalo con dos estaciones.
6. **Riesgos.** Haz una tabla de riesgos de la estación de BiciTuria (sensores, cámara, altavoz, pantalla, conexión) con su probabilidad, impacto y medida, y relaciona alguna medida con el Reglamento de ciberresiliencia.

{{% /steps %}}

#### Lista de comprobación

- [ ] Ataque al broker abierto demostrado.
- [ ] Configuración explicada.
- [ ] Broker con TLS, claves y ACL en marcha.
- [ ] Cinco casos comprobados.
- [ ] ACL por dispositivo.
- [ ] Tabla de riesgos.

---

## Práctica 7.5 · Un cuadro de mando para decidir

{{< practica num="7.5" tipo="Análisis" duracion="3 h" nivel="2" ra="RA3: a, e" teo="7.8" entorno="Python · pandas · HTML" entrega="src/indicadores.py, cuadro.html e informes/p7_5-decisiones.md" >}}

{{< teoria "7.5" >}}

#### Objetivo

Calcular indicadores a partir de los datos y proponer decisiones justificadas.

#### Desarrollo

{{% steps %}}

1. **Ejecutar.** Descarga {{< descarga "recursos/indicadores.py" >}}, ejecútalo con los datos de un año y abre `cuadro.html`. Comprueba los indicadores del apartado 8.
2. **Definir.** Cambia la definición de «vacía» a «menos de 2 bicis». ¿Cómo cambian los indicadores y el orden de las estaciones?
3. **Cruzar.** Añade un indicador que cruce la ocupación con el tiempo: ¿se vacían menos las estaciones los días de lluvia? Añade otro con las incidencias por estación.
4. **Decidir.** Escribe tres decisiones concretas para el equipo de BiciTuria, cada una con el dato que la justifica, quién la toma y cómo se medirá su efecto.
5. **Accesibilidad.** Revisa que el cuadro se entiende sin colores (etiquetas con valores), que los gráficos tienen texto alternativo y que funciona con el teclado.

{{% /steps %}}

#### Lista de comprobación

- [ ] Cuadro generado y comprobado.
- [ ] Efecto de la definición del indicador.
- [ ] Dos indicadores cruzados.
- [ ] Tres decisiones con dato, responsable y medida.
- [ ] Cuadro accesible.

---

## Tarea del proyecto · La estación conectada

{{< practica etiqueta="Proyecto" num="UD07" tipo="Proyecto" duracion="2 h" nivel="2" ra="RA3: a, b, c, d, e" teo="7.1 7.8" entorno="Markdown · diagrama" entrega="informes/estacion-conectada.md" >}}

{{< teoria "7.P" >}}

#### Objetivo

Diseñar la estación conectada de BiciTuria integrando lo construido en la unidad.

#### Desarrollo

{{% steps %}}

1. **Diagrama.** Dibuja la arquitectura completa: sensores, cámara y altavoz de la estación, conectividad, broker, recolector, nube, servicio de predicción y cuadro de mando.
2. **Convergencia.** Explica qué medios convergen (voz, datos, sonido, imagen) y qué ventajas concretas aporta unificarlos.
3. **Seguridad.** Resume las medidas de seguridad de cada capa con lo probado en la práctica 7.4.
4. **Decisiones.** Incluye las decisiones de la práctica 7.5 y decide razonadamente si BiciTuria necesita una cadena de bloques.

{{% /steps %}}

#### Lista de comprobación

- [ ] Arquitectura completa dibujada.
- [ ] Convergencia y ventajas explicadas.
- [ ] Seguridad por capas.
- [ ] Decisiones y valoración de la cadena de bloques.
