---
title: "Entorno de trabajo"
weight: 4
bookToc: true
---

# Entorno de trabajo

## Lo que necesitas

Todo el curso funciona **en tu ordenador, sin cuentas en la nube ni tarjeta de crédito**. Basta un portátil normal: 8 GB de RAM (16 GB mejor), 20 GB libres y cualquier sistema operativo. No hace falta tarjeta gráfica: los modelos del curso están pensados para entrenar en CPU en minutos.

| Herramienta | Para qué | Versión de referencia |
|---|---|---|
| **Python** | el lenguaje del curso | 3.12 o 3.13 |
| **uv** | instala Python, crea el entorno virtual y gestiona dependencias | 0.9 o posterior |
| **JupyterLab** | cuadernos para explorar y experimentar | 4.x |
| **VS Code** (opcional) | editor con extensiones de Python y Jupyter | la última |
| **Git** | control de versiones del proyecto | 2.40 o posterior |
| **Docker** (algunos módulos) | bases de datos y servicios sin instalarlos | Docker Engine o Desktop 28 |

## Instalar uv y crear el proyecto

[uv](https://docs.astral.sh/uv/) sustituye a `pip`, `venv` y `pyenv` con una sola herramienta muy rápida. Se instala con una línea:

```bash
# Linux y macOS
curl -LsSf https://astral.sh/uv/install.sh | sh
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Crea el repositorio de BiciTuria y su entorno (solo la primera vez):

```bash
uv init bicituria --python 3.12     # crea la carpeta con pyproject.toml
cd bicituria
uv add jupyterlab pandas matplotlib seaborn scikit-learn
git init && echo -e "datos/\n.venv/\n.ipynb_checkpoints/\n.env" > .gitignore
```

Cada día, para trabajar:

```bash
cd bicituria
uv run jupyter lab                  # abre JupyterLab en el navegador con el entorno del proyecto
```

`uv run` activa el entorno virtual `.venv` por ti. Si un compañero clona tu repositorio, le basta `uv sync` para tener exactamente las mismas versiones, porque quedan apuntadas en `uv.lock`.

> [!TIP]
> **Desde cero.** Un **entorno virtual** es una carpeta con su propio Python y sus propias bibliotecas, separada del resto del sistema. Así un proyecto puede usar pandas 2 y otro pandas 3 sin pelearse. `uv` crea uno por proyecto en `.venv/`.

## Repaso exprés de Python

Si vienes de Java o JavaScript, esto es lo que más vas a usar:

```python
# listas, diccionarios y comprensiones
estaciones = [{"id": 1, "barrio": "Ruzafa", "capacidad": 20}, {"id": 2, "barrio": "Cabanyal", "capacidad": 15}]
grandes = [e["id"] for e in estaciones if e["capacidad"] >= 20]      # [1]
por_barrio = {e["barrio"]: e["capacidad"] for e in estaciones}      # {'Ruzafa': 20, 'Cabanyal': 15}

# funciones con valores por defecto y anotaciones de tipo
def ocupacion(bicis: int, capacidad: int = 20) -> float:
    return bicis / capacidad

# leer un CSV con pandas
import pandas as pd
viajes = pd.read_csv("datos/viajes.csv", parse_dates=["inicio", "fin"])
viajes.groupby(viajes["inicio"].dt.hour)["id"].count().plot(kind="bar")
```

Para un repaso más largo, el [tutorial oficial de Python en español](https://docs.python.org/es/3/tutorial/) es muy bueno.

## Asistentes de IA

En este curso estudias cómo funcionan los asistentes de IA, así que puedes usarlos, con dos condiciones: **declarar** en el `README.md` qué les has pedido y **entender** cada línea que entregas. Nunca pegues en un asistente externo datos personales reales: los de BiciTuria son sintéticos, los de una empresa no.

## Herramientas de este módulo

Este módulo usa más herramientas que los otros dos del curso. Instálalas cuando llegue la unidad que las necesita.

| Herramienta | Unidad | Instalación |
|---|---|---|
| **Python 3.12** con uv | Todas | `uv add jupyterlab pandas scikit-learn` |
| **Lectura de formatos** | UD02 | `uv add lxml defusedxml jsonschema pyyaml beautifulsoup4` |
| **Node.js 22** | UD01, UD02, UD06 | Instalador oficial de nodejs.org |
| **Java 21** (JDK) | UD01 | Paquete `openjdk-21-jdk` o instalador de Adoptium |
| **R** | UD01 | Paquete `r-base` o la imagen Docker `r-base` |
| **KNIME Analytics Platform** | UD04 | Descarga gratuita de knime.com |
| **Orange** | UD04 | `uv add orange3` y después `uv run orange-canvas` |
| **FLAML** (AutoML) | UD04 | `uv add "flaml[automl]"` |
| **Ollama** | UD03 | Imagen Docker `ollama/ollama` |
| **espeak-ng** | UD03 | Paquete `espeak-ng` (opcional, para oír al asistente) |
| **Keras 3 y TensorFlow** | UD05 | `uv add tensorflow tensorboard` (CPU); Keras 3 viene incluido |
| **FastAPI** | UD06 | `uv add fastapi uvicorn` |
| **ONNX** | UD01, UD05 | `uv add skl2onnx onnxruntime` y, para Keras, `uv add tf2onnx` |
| **Docker** | UD03, UD06, UD07 | Docker Engine o Docker Desktop |
| **Mosquitto** (MQTT) | UD07 | Imagen Docker `eclipse-mosquitto` y `uv add paho-mqtt` |

> [!WARNING]
> Las claves de los servicios en la nube (UD03) van en un fichero `.env` que **nunca** se sube al repositorio: añádelo al `.gitignore` y sube solo un `env.ejemplo` con los nombres de las variables. Si una clave se publica por error, se revoca enseguida en la consola del proveedor.

Los ficheros de apoyo de las prácticas están en la carpeta de recursos de cada unidad, enlazados desde la teoría.
