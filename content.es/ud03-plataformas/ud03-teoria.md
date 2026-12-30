---
title: "UD03 · Teoría"
weight: 1
bookToc: true
---

# UD03 · Plataformas y servicios de IA

## Resumen del tema

BiciTuria quiere clasificar automáticamente las incidencias que llegan sin categoría, responder por voz a quien pregunta por una estación y entrenar sus modelos sin comprar servidores. ¿Lo programa todo desde cero, contrata un servicio de IA en la nube o descarga un modelo abierto y lo ejecuta en su propio equipo? En esta unidad conoces las **plataformas de IA**: qué ofrecen AWS, Microsoft, Google e IBM, cómo funcionan los **asistentes de voz**, qué aportan los **modelos abiertos y locales**, cómo se consume un servicio de IA a través de una **API** sin dejar las claves a la vista y con qué criterios se elige una plataforma.

{{< ra "RA2:a" >}}

> [!TIP]
> **Desde cero.** Usar una plataforma de IA es como alquilar en lugar de construir. Puedes construir tu propia cocina (programar el modelo), alquilar una cocina equipada por horas (un servicio de aprendizaje automático en la nube) o pedir el plato hecho (una API que ya devuelve la respuesta). Cuanto más hecho te lo dan, menos trabajo y menos control.

### Objetivos de aprendizaje

- Clasificar las plataformas de IA según el nivel de servicio que ofrecen.
- Describir los servicios de IA de los principales proveedores y los asistentes de voz.
- Consumir un servicio de IA a través de una API REST, con las claves fuera del código.
- Ejecutar un modelo de lenguaje en local y compararlo con un servicio en la nube.
- Evaluar plataformas con criterios técnicos, económicos y legales.

---

## 1. Qué es una plataforma de IA

Una **{{< g "plataforma_ia" "plataforma de IA" >}}** es un conjunto de herramientas y servicios que facilita crear, entrenar, desplegar o usar modelos de inteligencia artificial. Se distinguen por **cuánto trabajo hacen por ti**:

| Nivel | Qué te dan | Qué haces tú | Ejemplos |
|---|---|---|---|
| Bibliotecas | Algoritmos ya programados | Todo lo demás: datos, entrenamiento, servidor | scikit-learn, PyTorch, TensorFlow |
| Plataformas de aprendizaje automático | Cuadernos, cómputo, registro de modelos, despliegue | Preparar datos y entrenar tu modelo | Amazon SageMaker AI, Azure Machine Learning, Gemini Enterprise Agent Platform |
| Servicios de IA preentrenados | Una API que ya resuelve una tarea (traducir, reconocer texto, voz) | Enviar datos y usar la respuesta | Amazon Comprehend, Foundry Tools de Azure, Cloud Vision |
| Modelos fundacionales | Modelos grandes de lenguaje o de imagen por API | Diseñar las instrucciones y conectarlos | Amazon Bedrock, Microsoft Foundry, Gemini, watsonx.ai |
| Asistentes y agentes | Un producto completo que conversa | Añadir habilidades o conectar tus datos | Alexa, Gemini, Bixby, Copilot |

La frontera no es rígida: los proveedores combinan niveles y **cambian de nombre** sus productos a menudo. En 2026 Azure AI Foundry pasó a llamarse **Microsoft Foundry** (y Azure AI Services, **Foundry Tools**) y Google sustituyó **Vertex AI** por la **Gemini Enterprise Agent Platform**. Lo que conviene aprender es **qué tipo de servicio** es cada uno; el nombre comercial se consulta en la documentación del momento.

{{< practicas "3.1" >}}

## 2. Los grandes proveedores en la nube

Los tres grandes proveedores ofrecen servicios en todos los niveles:

| Necesidad | AWS | Microsoft Azure | Google Cloud |
|---|---|---|---|
| Entrenar y desplegar modelos propios | SageMaker AI | Azure Machine Learning | Gemini Enterprise Agent Platform |
| Modelos fundacionales por API | Bedrock | Microsoft Foundry | Gemini Enterprise Agent Platform |
| Texto (sentimiento, entidades, idioma) | Comprehend | Foundry Tools: Language | Natural Language API |
| Imagen | Rekognition | Foundry Tools: Vision | Cloud Vision |
| Voz a texto y texto a voz | Transcribe, Polly | Foundry Tools: Speech | Speech-to-Text, Text-to-Speech |
| Bots conversacionales | Lex | Copilot Studio | Dialogflow |
| Traducción | Translate | Translator | Translation API |

**IBM** fue pionera con **Watson**, el sistema que en 2011 ganó el concurso de televisión *Jeopardy!*; hoy su oferta se agrupa en **watsonx** (watsonx.ai para modelos, watsonx.data para datos, watsonx.governance para la gobernanza) y se orienta a empresas que necesitan control y despliegue en sus propios servidores.

Los servicios gestionados se pagan **por uso** (por hora de cómputo, por mil caracteres, por millón de *tokens*), tienen **cuotas** y se ejecutan en **regiones** concretas. Para datos personales de personas de la Unión Europea importa que el proveedor permita elegir una región europea y firme un contrato de encargo de tratamiento conforme al RGPD.

{{< practicas "3.2" >}}

## 3. Asistentes de voz

Un **{{< g "asistente_voz" "asistente de voz" >}}** encadena varias piezas: detección de la palabra de activación («Alexa…»), **reconocimiento de voz** (voz a texto), **comprensión del lenguaje** (qué quiere el usuario), la **acción** (consultar un servicio) y la **síntesis de voz** (texto a voz).

La comprensión clásica se basa en un **modelo de interacción**:

- Una **{{< g "intencion" "intención" >}}** es lo que el usuario quiere hacer: `BicisLibres`, `AnclajesLibres`, `Prevision`.
- Cada intención tiene **frases de ejemplo**: «¿cuántas bicis hay en {estacion}?», «¿quedan bicis en {estacion}?».
- Los **huecos** (*slots*) son los datos variables de la frase, con un tipo: `estacion` es una de las 60 estaciones del catálogo; `hora`, un número.

| Asistente | Empresa | Situación en 2026 | Cómo se amplía |
|---|---|---|---|
| Alexa (y Alexa+) | Amazon | Alexa+ añade un modelo generativo a los altavoces Echo | Alexa Skills Kit: modelo de interacción y una función en la nube |
| Google Assistant / Gemini | Google | En 2026 Gemini ha sustituido a Assistant en los móviles Android | Las Conversational Actions cerraron en 2023; ahora, integraciones con Gemini y apps Android |
| Bixby | Samsung | Renovado en One UI 8.5 con búsqueda de Perplexity | Bixby Developer Studio (cápsulas) |
| Cortana | Microsoft | Retirada en Windows desde 2023; la sustituye Copilot | Copilot Studio y agentes |
| Siri | Apple | Integrada en iOS con Apple Intelligence | App Intents |

La tendencia es clara: los asistentes basados solo en intenciones están siendo sustituidos por **modelos de lenguaje** que entienden frases libres y llaman a herramientas. Pero el modelo de intenciones sigue siendo útil cuando las acciones son pocas, hay que **controlar exactamente qué se hace** y no se pueden enviar los datos a un tercero.

{{< animacion titulo="De la voz a la respuesta" alto="270" >}}
nodos:
  - {id: u, x: 60, y: 120, t: "Usuario", forma: pc, w: 90, h: 60, c: 1}
  - {id: asr, x: 200, y: 60, t: "Voz a texto", forma: caja, w: 120, h: 44, c: 1}
  - {id: nlu, x: 360, y: 60, t: "Intención y huecos", forma: caja, w: 150, h: 44, c: 2}
  - {id: acc, x: 530, y: 120, t: "Consultar datos", forma: caja, w: 130, h: 44, c: 2}
  - {id: tts, x: 290, y: 185, t: "Texto a voz", forma: caja, w: 120, h: 44, c: 1}
  - {id: m, x: 320, y: 250, t: "", forma: texto, w: 620, h: 20}
flechas:
  - {id: f1, de: u, a: asr}
  - {id: f2, de: asr, a: nlu}
  - {id: f3, de: nlu, a: acc}
  - {id: f4, de: acc, a: tts}
  - {id: f5, de: tts, a: u}
pasos:
  - texto: "El usuario pregunta en voz alta: «¿Cuántas bicis hay en Plaza de la Seda?»."
    mostrar: [u, m]
    cambiar: {m: "Una pregunta hablada"}
  - texto: "El **reconocimiento de voz** convierte el audio en texto."
    mostrar: [asr, f1]
    resaltar: [asr]
    cambiar: {m: "«cuántas bicis hay en plaza de la seda»"}
  - texto: "La **comprensión** decide la intención y rellena los huecos con su tipo."
    mostrar: [nlu, f2]
    resaltar: [nlu]
    cambiar: {m: "BicisLibres · estacion = Plaza de la Seda"}
  - texto: "La **acción** consulta los datos de ocupación de esa estación."
    mostrar: [acc, f3]
    resaltar: [acc]
    cambiar: {m: "bicis = 0"}
  - texto: "La **síntesis de voz** responde: «En Plaza de la Seda ahora no quedan bicis»."
    mostrar: [tts, f4, f5]
    resaltar: [tts]
    cambiar: {m: "Respuesta hablada"}
{{< /animacion >}}

{{< practicas "3.3" >}}

## 4. Modelos abiertos y modelos locales

Un **modelo abierto** publica sus pesos para que cualquiera lo descargue y lo ejecute; un **{{< g "modelo_local" "modelo local" >}}** es el que se ejecuta en tu propio equipo o servidor, sin enviar los datos fuera.

- **Hugging Face** es el gran repositorio de modelos y conjuntos de datos abiertos, cada uno con su ficha (unidad 2) y su **licencia**. «Abierto» no siempre significa libre: algunas licencias prohíben ciertos usos o limitan el uso comercial.
- **Ollama** y **llama.cpp** ejecutan modelos de lenguaje en un ordenador corriente. Ollama descarga el modelo con una orden (`ollama pull qwen3:0.6b`) y ofrece una API compatible con la de OpenAI en `http://localhost:11434/v1`.
- Los modelos pequeños (de 0,5 a 4 mil millones de parámetros) caben en la memoria de un portátil, sobre todo **cuantizados** (pesos guardados con 4 u 8 bits en lugar de 16 o 32).

| | Servicio en la nube | Modelo local |
|---|---|---|
| Calidad | Los modelos más capaces | Menor en modelos pequeños |
| Coste | Por uso; crece con el volumen | Hardware y electricidad; fijo |
| Privacidad | Los datos salen a un tercero | Los datos no salen |
| Latencia | Depende de la red | Depende del equipo |
| Mantenimiento | Lo hace el proveedor | Lo haces tú |
| Dependencia | Del proveedor y sus cambios | De tu infraestructura |

No siempre hace falta un modelo de lenguaje. Las incidencias de BiciTuria repiten solo 216 frases distintas: un clasificador TF-IDF entrenado con las 1844 incidencias ya etiquetadas acierta el 100 % en validación cruzada, en milisegundos y sin coste. Un modelo de lenguaje aporta cuando **no hay ejemplos etiquetados** o los textos son muy variados.

{{< practicas "3.4" >}}

## 5. APIs REST y SDK

Casi todos los servicios de IA se consumen con una **{{< g "api" "API" >}}** REST: el programa envía una **petición HTTP** a una URL con un cuerpo JSON y recibe una respuesta JSON.

```python
import json, os, urllib.request

cuerpo = {"model": os.environ["IA_MODELO"], "temperature": 0,
          "messages": [{"role": "user", "content": "Clasifica: «frena muy poco delante»"}]}
peticion = urllib.request.Request(os.environ["IA_URL"] + "/chat/completions",
                                  json.dumps(cuerpo).encode(),
                                  {"Content-Type": "application/json",
                                   "Authorization": "Bearer " + os.environ["IA_CLAVE"]})
with urllib.request.urlopen(peticion, timeout=60) as r:
    print(json.load(r)["choices"][0]["message"]["content"])
```

Conceptos que aparecen en cualquier API:

- **Autenticación**: una clave o un token en la cabecera `Authorization`.
- **Códigos de estado**: 200 correcto, 400 petición mal formada, 401 sin permiso, 429 demasiadas peticiones, 5xx error del servidor.
- **Cuotas y límites**: peticiones por minuto o *tokens* por minuto. Ante un 429 se **reintenta** con espera exponencial (1 s, 2 s, 4 s…).
- **Tiempo de espera** (*timeout*): sin él, un programa puede quedarse colgado para siempre.
- **Coste**: muchas APIs devuelven el número de *tokens* usados; conviene registrarlo.

Un **{{< g "sdk" "SDK" >}}** es una biblioteca del proveedor que envuelve la API: `boto3` para AWS, `azure-ai-*` para Azure, `google-genai` para Google. Ahorra trabajo, pero ata el código a un proveedor. Muchos servicios y Ollama aceptan el formato de la API de chat de OpenAI, de modo que **el mismo cliente** sirve para un modelo local y para varios proveedores cambiando solo la URL, el modelo y la clave.

Lo que devuelve un modelo de lenguaje es **texto generado**, no un dato fiable: aunque se le pida JSON, puede contestar con una frase. La respuesta se **valida** siempre (unidad 2) y lo que no cumple el esquema se descarta o se revisa.

{{< practicas "3.5" >}}

## 6. Claves y secretos

Una clave de API es como la tarjeta de crédito del proyecto: quien la tiene gasta a tu nombre. Las reglas:

1. **Nunca en el código** ni en el repositorio. Se guardan en un fichero `.env` que está en `.gitignore`, y en el repositorio solo va un ejemplo sin valores (`env.ejemplo`).
2. En producción, en un **gestor de secretos** (AWS Secrets Manager, Azure Key Vault, los secretos de GitHub Actions o de Kubernetes).
3. **Mínimo privilegio**: una clave por aplicación, con solo los permisos que necesita y un límite de gasto.
4. **Rotarlas** periódicamente y **revocarlas** en cuanto se sospeche una fuga. GitHub detecta claves conocidas en los *push* y las bloquea, pero no hay que confiar en ello.
5. Nunca en el **navegador**: cualquier clave que llegue al JavaScript de una página la puede leer el usuario. El navegador llama a tu servidor y es el servidor el que llama a la API.

> [!WARNING]
> **Error típico:** borrar la clave en el siguiente commit y quedarse tranquilo. Sigue en el historial. Revócala y crea otra.

{{< ilustra id="ud03-clave" alt="La clave de la API no va en la página ni en el repositorio, donde cualquiera la ve. Se guarda en el servidor, en una variable de entorno: el navegador habla con tu servidor y él, con la clave, llama a la plataforma." pie="La clave se queda en el servidor; el navegador nunca la ve." >}}

{{< practicas "3.6" >}}

## 7. Datos, privacidad y responsabilidad

Enviar datos a un servicio de IA es una **comunicación de datos** a un tercero. Antes de hacerlo:

- ¿Hay **datos personales**? Las incidencias pueden incluir nombres, teléfonos o ubicaciones. Se seudonimizan o se eliminan antes de enviar.
- ¿Dónde se tratan? **Región** de la UE o garantías para transferencias internacionales.
- ¿El proveedor **usa los datos para entrenar** sus modelos? Las condiciones de los planes empresariales suelen excluirlo; las de los planes gratuitos, no siempre.
- ¿Qué obligaciones del **Reglamento de IA** aplican? Usar un modelo de propósito general no exime de las obligaciones del sistema que se construye con él (unidad 6 de Modelos de IA).

{{< practicas "3.7" >}}

## 8. Criterios para elegir una plataforma

| Criterio | Preguntas |
|---|---|
| Adecuación | ¿Resuelve la tarea con la calidad necesaria? ¿Lo he medido con mis datos? |
| Coste | ¿Cuánto cuesta al volumen previsto? ¿Y si se multiplica por diez? |
| Rendimiento | ¿Latencia y capacidad suficientes? ¿Cuotas? |
| Privacidad y cumplimiento | ¿Región europea, contrato RGPD, uso de los datos para entrenar? |
| Dependencia del proveedor | ¿Puedo cambiar de proveedor? ¿Uso formatos y APIs estándar? |
| Integración | ¿SDK para mis lenguajes? ¿Encaja con mi infraestructura? |
| Soporte y madurez | ¿Documentación, comunidad, acuerdos de nivel de servicio? ¿Cuánto tiempo lleva el producto? |
| Sostenibilidad | ¿Cuánta energía consume? ¿Hace falta un modelo tan grande? |

Se ponderan en una **matriz de decisión** como la de la unidad 1, y las cifras de calidad y coste se obtienen con **pruebas propias**, no de la publicidad.

{{< practicas "3.8" >}}

## Autoevaluación

{{< quiz >}}
- q: "BiciTuria quiere detectar el idioma de las incidencias sin entrenar nada. ¿Qué nivel de plataforma encaja?"
  options: ["Una biblioteca", "Un servicio de IA preentrenado", "Una plataforma de aprendizaje automático", "Un asistente de voz"]
  answer: 1
  explain: "Envía el texto y recibe el idioma."
- q: "En un modelo de interacción, ¿qué es «estacion» en «¿cuántas bicis hay en {estacion}?»?"
  options: ["Una intención", "Un hueco con un tipo", "Una palabra de activación", "Una respuesta"]
  answer: 1
  explain: "Es el dato variable de la frase."
- q: "Una API devuelve el código 429. ¿Qué haces?"
  options: ["Cambiar la clave", "Reintentar con espera exponencial", "Repetir la petición sin parar", "Abandonar el proyecto"]
  answer: 1
  explain: "429 significa demasiadas peticiones."
- q: "¿Dónde debe estar la clave de la API en una web que llama a un modelo?"
  options: ["En el JavaScript de la página", "En el servidor, en un .env o un gestor de secretos", "En el README", "En la URL"]
  answer: 1
  explain: "Lo que llega al navegador lo puede leer cualquiera."
- q: "¿Qué ventaja principal tiene un modelo local frente a un servicio en la nube?"
  options: ["Siempre es más preciso", "Los datos no salen de tu infraestructura", "No necesita hardware", "No hay que mantenerlo"]
  answer: 1
  explain: "Ganas privacidad y pierdes comodidad."
- q: "Las incidencias repiten pocas frases y hay 1844 etiquetadas. ¿Qué es más sensato?"
  options: ["Un modelo de lenguaje enorme", "Un clasificador sencillo entrenado con las etiquetadas", "Etiquetarlas a mano para siempre", "No hacer nada"]
  answer: 1
  explain: "Acierta el 100 % en milisegundos y sin coste."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud03-plataformas/ud03-juego/): quiz, parejas y caza de errores.
