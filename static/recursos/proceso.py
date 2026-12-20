"""Ejecuta el proceso BPMN de gestión de incidencias con SpiffWorkflow.

Las tareas de script se ejecutan solas; la tarea de usuario «Clasificar a mano» se
resuelve aquí pidiendo la categoría por teclado (o con --auto, con una categoría fija).
Uso: python3 proceso.py datos/incidencias.csv [--n 20] [--auto]
"""
import argparse, collections, csv
from SpiffWorkflow.bpmn.parser import BpmnParser
from SpiffWorkflow.bpmn.workflow import BpmnWorkflow
from SpiffWorkflow.bpmn.script_engine import PythonScriptEngine, TaskDataEnvironment
from SpiffWorkflow.util.task import TaskState

PALABRAS = {"anclaje": ["anclaje", "estación", "dejar la bici"], "frenos": ["fren"], "rueda": ["rueda", "pinch"],
            "sillín": ["sillín"], "luces": ["luz", "luces"], "cadena": ["cadena"]}


def clasificar(texto):
    t = texto.lower()
    return next((c for c, ps in PALABRAS.items() if any(p in t for p in ps)), None)


ap = argparse.ArgumentParser()
ap.add_argument("csv"); ap.add_argument("--n", type=int, default=20); ap.add_argument("--auto", action="store_true")
a = ap.parse_args()

parser = BpmnParser()
parser.add_bpmn_file("incidencia.bpmn")
spec = parser.get_spec("gestion_incidencia")
motor = PythonScriptEngine(environment=TaskDataEnvironment({"clasificar": clasificar}))

resumen = collections.Counter()
for fila in list(csv.DictReader(open(a.csv, encoding="utf-8")))[:a.n]:
    wf = BpmnWorkflow(spec, script_engine=motor)
    wf.get_tasks(state=TaskState.READY)[0].data.update(texto=fila["texto"])
    wf.do_engine_steps()
    while not wf.is_completed():
        for t in wf.get_tasks(state=TaskState.READY, manual=True):        # tareas de usuario
            cat = "rueda" if a.auto else input(f"Categoría para «{fila['texto']}»: ").strip()
            t.data["categoria"] = cat
            t.run()
            resumen["a mano"] += 1
        wf.do_engine_steps()
    d = wf.last_task.data
    resumen[d["equipo"]] += 1
    resumen["bloqueadas"] += bool(d.get("bloqueada"))
    print(f"{fila['texto'][:42]:42} → {d['categoria']:8} urgente={d['urgente']!s:5} equipo={d['equipo']}")
print(dict(resumen))
