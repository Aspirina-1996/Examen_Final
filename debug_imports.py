# debug_imports.py
import os, json, inspect, sys

print("=== DEBUG IMPORTS / RUTAS ===")
print("cwd:", os.getcwd())
print("__file__:", __file__)

# Asegurar que el path del proyecto esté primero
proj_dir = os.path.dirname(__file__)
if proj_dir not in sys.path:
    sys.path.insert(0, proj_dir)
print("sys.path[0]:", sys.path[0])

# Importar lector_json y mostrar desde dónde se carga
import lector_json
print("lector_json path:", inspect.getfile(lector_json))
print("lector_json.VERSION:", getattr(lector_json, "VERSION", "<sin VERSION>"))

# Verificar el JSON que se usará
json_path = os.path.join(proj_dir, "archivo1.json")
print("JSON path esperado:", json_path)

with open(json_path, "r", encoding="utf-8") as f:
    data = json.load(f)

print("Tipo JSON:", type(data).__name__)
try:
    print("Len JSON:", len(data))
except Exception:
    print("Len JSON: n/a")

if isinstance(data, list) and data:
    print("Primer item es dict?:", isinstance(data[0], dict))
    print("Primer item keys:", list(data[0].keys()))
print("=== FIN DEBUG ===")
