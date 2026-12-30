---
title: "UD06 · Teoría"
weight: 1
bookToc: true
---

# UD06 · Una aplicación de IA de principio a fin

## Resumen del tema

Un modelo guardado en un fichero no sirve a nadie hasta que forma parte de una **aplicación**: algo que recibe peticiones, comprueba los datos, calcula la predicción, la devuelve, deja constancia de lo que ha hecho y sigue funcionando día tras día. En esta unidad construyes la aplicación de previsión de BiciTuria de principio a fin: un **servicio web con FastAPI** que valida las entradas con **Pydantic** y ejecuta el modelo ONNX, una **página web** que lo consulta, **pruebas automáticas**, un **contenedor** Docker, un **registro** de predicciones para **evaluar el modelo en uso** y el papel de los **asistentes de programación** en todo ello.

{{< ra "RA2:c,d,e" >}}

> [!TIP]
> **Desde cero.** Piensa en el modelo como en el motor de un coche. El motor solo no te lleva a ningún sitio: hace falta la carrocería (la aplicación), los mandos (la página web), los controles de la ITV (las pruebas), un garaje que lo proteja (el contenedor) y un cuentakilómetros que avise cuando algo va mal (el registro).

### Objetivos de aprendizaje

- Diseñar la arquitectura de una aplicación que usa un modelo de IA.
- Implementar un servicio de predicción con FastAPI y validar sus entradas con Pydantic.
- Consumir el servicio desde una página web con JavaScript.
- Probar, empaquetar y desplegar la aplicación en un contenedor.
- Registrar las predicciones y evaluar el modelo en uso.
- Usar asistentes de programación con criterio y conocer sus riesgos.

---

## 1. Arquitectura de una aplicación de IA

La aplicación de previsión tiene cuatro piezas:

| Pieza | Qué hace | Tecnología |
|---|---|---|
| Interfaz | Recoge los datos y muestra la previsión | HTML y JavaScript |
| Servicio | Recibe la petición, valida, predice y responde | FastAPI, Pydantic |
| Modelo | Calcula la predicción | ONNX Runtime con `demanda.onnx` (unidad 1) |
| Registro | Guarda cada predicción para evaluarla después | Fichero JSONL o base de datos |

Separar el **modelo** del **servicio** permite cambiar uno sin tocar el otro: se reentrena el modelo, se exporta otra vez a ONNX y el servicio sigue igual. Se habla de servir el modelo **en línea** (una petición, una respuesta, en milisegundos) o **por lotes** (calcular de noche las previsiones de todo el día siguiente). BiciTuria necesita las dos: la página consulta en línea y el reparto de bicis se planifica con lotes.

{{< animacion titulo="Una petición de principio a fin" alto="270" >}}
nodos:
  - {id: w, x: 70, y: 120, t: "Página web", forma: pc, w: 100, h: 60, c: 1}
  - {id: v, x: 240, y: 120, t: "Validar (Pydantic)", forma: caja, w: 140, h: 44, c: 2}
  - {id: o, x: 410, y: 60, t: "Modelo ONNX", forma: cilindro, w: 120, h: 60, c: 3}
  - {id: r, x: 400, y: 190, t: "Registro JSONL", forma: cilindro, w: 130, h: 60, c: 3}
  - {id: e, x: 565, y: 190, t: "Evaluar en uso", forma: caja, w: 125, h: 44, c: 2}
  - {id: m, x: 330, y: 255, t: "", forma: texto, w: 620, h: 20}
flechas:
  - {id: f1, de: w, a: v}
  - {id: f2, de: v, a: o}
  - {id: f3, de: v, a: r}
  - {id: f4, de: r, a: e}
pasos:
  - texto: "La página envía un **POST** a `/prediccion` con un JSON: hora, día, temperatura y viajes recientes."
    mostrar: [w, m]
    cambiar: {m: "Llega la petición"}
  - texto: "**Pydantic** comprueba tipos y límites. Una hora 30 se rechaza con un 422 y un mensaje claro, sin llegar al modelo."
    mostrar: [v, f1]
    resaltar: [v]
    cambiar: {m: "Validar antes de predecir"}
  - texto: "**ONNX Runtime** calcula la previsión en menos de un milisegundo y el servicio la devuelve: 20,8 viajes."
    mostrar: [o, f2]
    viaje: [{de: v, a: o, t: "x", c: 2}]
    resaltar: [o]
    cambiar: {m: "Predecir"}
  - texto: "Cada predicción se **registra** con sus entradas. Cuando se conocen los viajes reales, se compara y se mide el error **en uso**."
    mostrar: [r, e, f3, f4]
    resaltar: [r, e]
    cambiar: {m: "Registrar y evaluar"}
{{< /animacion >}}

{{< practicas "6.1" >}}

## 2. El servicio con FastAPI y Pydantic

**{{< g "fastapi" "FastAPI" >}}** es un marco de Python para crear APIs web. Cada función decorada con `@app.get` o `@app.post` atiende una ruta, y los tipos de los parámetros sirven para validar, convertir y documentar.

**Pydantic** define el **contrato** de los datos con clases: los tipos y los límites que FastAPI comprueba antes de ejecutar la función.

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field
import numpy as np, onnxruntime as ort

sesion = ort.InferenceSession("app/demanda.onnx")     # se carga una vez, al arrancar

class Consulta(BaseModel):
    hora: int = Field(ge=0, le=23)
    dia: int = Field(ge=0, le=6)
    temp: float = Field(ge=-15, le=50)
    lag1: int = Field(ge=0, le=500)
    lag24: int = Field(ge=0, le=500)
    lag168: int = Field(ge=0, le=500)

app = FastAPI(title="Previsión de demanda de BiciTuria")

@app.post("/prediccion")
def prediccion(c: Consulta):
    x = np.array([[c.hora, c.dia, c.temp, c.lag1, c.lag24, c.lag168]], np.float32)
    viajes = max(0.0, float(sesion.run(None, {"X": x})[0].ravel()[0]))
    return {"viajes": round(viajes, 1)}
```

- El modelo se carga **una sola vez** al arrancar, no en cada petición.
- Si falta un campo, sobra uno o un valor está fuera de rango, FastAPI responde **422** con el detalle del error, sin ejecutar la función.
- La salida se **acota** (`max(0, …)`): un modelo de regresión puede devolver viajes negativos, y la aplicación no debe mostrarlos.
- FastAPI genera la **documentación interactiva** en `/docs` (OpenAPI), con el esquema JSON de cada petición, como los de la unidad 2.
- Una ruta `/salud` permite comprobar que el servicio está vivo.

Se arranca con **Uvicorn**, un servidor ASGI: `uvicorn app.main:app --reload` en desarrollo.

{{< practicas "6.2" >}}

## 3. La interfaz web

La página consulta el servicio con `fetch`:

```javascript
const r = await fetch("/prediccion", {
  method: "POST",
  headers: {"Content-Type": "application/json"},
  body: JSON.stringify({hora: 8, dia: 1, temp: 15, lag1: 12, lag24: 20, lag168: 22}),
});
const datos = await r.json();
if (!r.ok) throw new Error(datos.detail?.[0]?.msg ?? r.statusText);
salida.textContent = `${datos.viajes.toLocaleString("es")} viajes previstos`;
```

Detalles que marcan la diferencia:

- La página se sirve **desde el mismo servicio** (`StaticFiles`), así que no hace falta abrir **CORS**, el mecanismo que impide a una web llamar a una API de otro dominio sin permiso.
- El resultado se escribe con `textContent`, nunca con `innerHTML`: si alguien consiguiera que el servicio devolviera HTML, no se ejecutaría (unidad 2, apartado 8).
- La página **valida también** en el formulario (`min`, `max`, `required`) para ayudar a quien la usa, pero la validación que protege es la del servidor: la del navegador se salta con facilidad.
- `aria-live="polite"` hace que un lector de pantalla anuncie el resultado cuando aparece.

En la unidad 1 viste la otra opción: ejecutar el modelo **en el navegador** con ONNX Runtime Web, sin servidor. Es útil cuando el modelo es pequeño y no es secreto, pero no deja registro de las predicciones ni permite cambiar el modelo sin que los usuarios recarguen.

{{< practicas "6.3" >}}

## 4. Pruebas automáticas

Las pruebas comprueban que la aplicación hace lo que debe y que no se rompe al cambiarla. Con **pytest** y el `TestClient` de FastAPI se prueban las rutas sin arrancar el servidor:

```python
from fastapi.testclient import TestClient
from app.main import app

cliente = TestClient(app)
EJEMPLO = {"hora": 8, "dia": 1, "temp": 15, "lag1": 12, "lag24": 20, "lag168": 22}

def test_prediccion_conocida():
    r = cliente.post("/prediccion", json=EJEMPLO)
    assert r.status_code == 200
    assert r.json()["viajes"] == pytest.approx(20.8, abs=0.05)

@pytest.mark.parametrize("campo,valor", [("hora", 24), ("dia", 7), ("lag1", -1), ("temp", "calor")])
def test_rechaza_valores_fuera_de_rango(campo, valor):
    assert cliente.post("/prediccion", json={**EJEMPLO, campo: valor}).status_code == 422
```

En una aplicación de IA hay tres tipos de pruebas:

| Tipo | Qué comprueba | Ejemplo |
|---|---|---|
| Del código | Rutas, validación, errores | Un 422 si la hora es 24 |
| Del modelo | Que el modelo cargado es el esperado | La entrada de ejemplo da 20,8 |
| De comportamiento | Propiedades que deben cumplirse siempre | La previsión nunca es negativa; con más lluvia no hay más viajes |

Las nueve pruebas del servicio tardan medio segundo. Se ejecutan en cada cambio con un flujo de **integración continua** (GitHub Actions), y si alguna falla, el cambio no se despliega.

{{< ilustra id="ud06-piramide" alt="Pirámide de pruebas. Abajo, muchas pruebas unitarias, rápidas. En medio, algunas de integración. Arriba, pocas de extremo a extremo, lentas." pie="Muchas pequeñas y rápidas abajo; pocas y lentas arriba." >}}

{{< practicas "6.4" >}}

## 5. El contenedor

Un **{{< g "contenedor" "contenedor" >}}** empaqueta la aplicación con sus dependencias para que funcione igual en cualquier máquina:

```dockerfile
FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ app/
COPY web/ web/
RUN useradd --create-home prevision && mkdir registros && chown prevision registros
USER prevision
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/salud')"
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

- Las dependencias van **fijadas** con versión exacta en `requirements.txt`, y se copian antes que el código para aprovechar la caché de capas.
- El proceso se ejecuta con un **usuario sin privilegios**.
- `HEALTHCHECK` permite a Docker saber si el servicio responde.
- Un `.dockerignore` deja fuera los registros, las pruebas y el `.env`.

La imagen ocupa unos 440 MB, casi todo Python y ONNX Runtime. Con Docker Compose se publica el puerto solo en `127.0.0.1` y se monta la carpeta de registros como volumen para que sobrevivan al contenedor. Un detalle práctico: el usuario del contenedor debe poder **escribir** en la carpeta montada, o el registro fallará con un error de permisos.

{{< practicas "6.5" >}}

## 6. Registro y monitorización

Cada predicción se guarda como una línea JSON con sus entradas, el resultado, la versión del modelo y el tiempo:

```json
{"ts": "2026-12-19T20:53:10+00:00", "hora": 8, "dia": 1, "temp": 15.0, "lag1": 12, "lag24": 20,
 "lag168": 22, "momento": null, "prevision": 20.76, "modelo": "1.0", "ms": 0.41}
```

Además del registro de predicciones, el servicio escribe **registros técnicos** (arranque, errores, peticiones) con el módulo `logging`, que Docker recoge (`docker logs`). En producción se envían a una herramienta de monitorización y se vigilan métricas como las **peticiones por minuto**, los **errores** y la **latencia**.

Qué **no** se registra: datos personales que no hagan falta, claves o *tokens*. El registro también es un tratamiento de datos y tiene que respetar el RGPD.

{{< practicas "6.6" >}}

## 7. Evaluar el modelo en uso

El error medido al entrenar es una **estimación**. El que importa es el que tiene el modelo **en uso**, con datos que no existían cuando se entrenó. Para medirlo, cada previsión guarda el **momento** al que se refiere; cuando pasa esa hora y se conocen los viajes reales, se comparan.

Simulando el uso del servicio durante noviembre y diciembre (1464 previsiones, una por hora) y comparando con los viajes reales:

| Semana que termina | MAE | ¿Alerta? |
|---|---|---|
| 8 de noviembre | 3,03 | No |
| 22 de noviembre | 3,45 | No |
| 20 de diciembre | 3,38 | No |
| 27 de diciembre | 3,76 | **Sí** |
| Total | 3,27 | |

El error en uso (3,27) es mayor que el de validación (2,95), algo normal porque el modelo se entrenó con datos hasta septiembre. La semana de **Navidad** supera el umbral de alerta (un 25 % más que el error de validación): los festivos se comportan de otra manera y el modelo no los conoce. Es la **deriva** que se estudió en Sistemas de aprendizaje automático, detectada ahora en una aplicación real. La respuesta puede ser añadir una variable de festivo, reentrenar con más meses o avisar al equipo de reparto de que esos días la previsión es menos fiable.

{{< ilustra id="ud06-deriva" alt="El error del modelo en uso. Los primeros meses se mantiene; al abrir una línea de tranvía nueva los datos cambian y el error sube hasta pasar el límite. Al reentrenar con datos nuevos vuelve a bajar." pie="El modelo no cambia, pero el mundo sí: hay que vigilarlo y reentrenar." >}}

{{< practicas "6.7" >}}

## 8. Asistentes de programación

Los **{{< g "asistente_codigo" "asistentes de programación" >}}** basados en modelos de lenguaje (GitHub Copilot, Claude Code, Gemini Code Assist, Cursor y otros) completan código, lo explican, escriben pruebas y hacen cambios en varios ficheros a partir de una petición en lenguaje natural. Son las herramientas de **generación de código** que el currículo menciona, y han cambiado la forma de programar.

Bien usados, ahorran tiempo en código repetitivo, en pruebas y en aprender una biblioteca nueva. Pero:

| Riesgo | Ejemplo | Qué hacer |
|---|---|---|
| Código que parece correcto y no lo es | Partir la serie temporal al azar | Revisar cada línea y ejecutar las pruebas |
| Bibliotecas o funciones inventadas | Un parámetro que no existe en esa versión | Comprobar en la documentación oficial |
| Paquetes falsos | Un nombre de paquete parecido a uno real, publicado con código malicioso | Instalar solo paquetes conocidos y verificar el nombre |
| Seguridad | Claves escritas en el código, validación ausente | Revisión de seguridad; nunca pegar secretos en el asistente |
| Datos | Enviar datos personales o código confidencial a un servicio externo | Conocer la política del proveedor y de la empresa |
| Aprendizaje | Copiar sin entender | Pedir explicaciones y ser capaz de rehacerlo a mano |

La regla es la misma que con el código de un compañero: **eres responsable de todo lo que entregas**, lo hayas escrito tú o no.

> [!TIP]
> **Pide al asistente que te lo explique.** Si no puedes contarle a otra persona qué hace cada línea, todavía no es tu código.

{{< practicas "6.8" >}}

## Autoevaluación

{{< quiz >}}
- q: "¿Qué hace FastAPI si la petición trae hora = 30?"
  options: ["Predice con hora 30", "Responde 422 con el detalle del error sin ejecutar la función", "Responde 500", "Cambia la hora a 23"]
  answer: 1
  explain: "Pydantic valida el contrato antes de entrar en la función."
- q: "¿Por qué el modelo se carga al arrancar el servicio y no en cada petición?"
  options: ["Porque es obligatorio", "Porque cargarlo cuesta tiempo y la petición debe responder en milisegundos", "Porque así ocupa menos", "Porque ONNX no permite otra cosa"]
  answer: 1
  explain: "Se carga una vez y se reutiliza."
- q: "¿Por qué la página escribe el resultado con textContent?"
  options: ["Porque es más rápido", "Para que no se ejecute HTML o código que pudiera venir en la respuesta", "Porque innerHTML no existe", "Para que se vea en negrita"]
  answer: 1
  explain: "Evita la inyección de código (XSS)."
- q: "¿Qué prueba es de comportamiento?"
  options: ["La ruta /salud responde 200", "La previsión nunca es negativa", "Falta un campo y responde 422", "El fichero existe"]
  answer: 1
  explain: "Una propiedad que debe cumplirse con cualquier entrada."
- q: "¿Por qué el contenedor ejecuta el servicio con un usuario sin privilegios?"
  options: ["Porque es más rápido", "Para limitar el daño si alguien compromete el servicio", "Porque root no puede usar Python", "Porque lo exige FastAPI"]
  answer: 1
  explain: "Principio de mínimo privilegio."
- q: "El MAE en uso de la semana de Navidad supera la alerta. ¿Qué indica?"
  options: ["Que el servicio está caído", "Una deriva: los festivos se comportan distinto y el modelo no los conoce", "Que el registro está mal", "Nada"]
  answer: 1
  explain: "Hay que añadir información de festivos o reentrenar."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud06-aplicacion/ud06-juego/): quiz, parejas y caza de errores.
