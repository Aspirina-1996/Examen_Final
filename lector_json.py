# lector_json.py  (VERSION: tolerante-v2)
import json
import os
import unicodedata

VERSION = "tolerante-v2"

class LectorJSON:
    def __init__(self, ruta_archivo: str):
        self.__ruta_archivo = ruta_archivo
        base_path = os.path.dirname(__file__)
        self.__ruta_resuelta = os.path.join(base_path, self.__ruta_archivo)

    def leer(self):
        print(f"[LectorJSON {VERSION}] Leyendo: {self.__ruta_resuelta}")
        with open(self.__ruta_resuelta, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Normaliza a lista:
        if isinstance(data, list):
            ests = data
        elif isinstance(data, dict):
            if "estudiantes" in data and isinstance(data["estudiantes"], list):
                ests = data["estudiantes"]
            elif any(k in data for k in ("nombre", "apellido", "consecutivo", "bd")):
                ests = [data]
            else:
                raise ValueError("El JSON dict no contiene 'estudiantes' ni un objeto válido de estudiante.")
        else:
            raise ValueError("El JSON debe contener una lista de estudiantes o un objeto válido.")

        if not all(isinstance(e, dict) for e in ests):
            raise ValueError("Cada estudiante debe ser un objeto JSON.")
        return ests

    @staticmethod
    def __normalizar_nombre(txt: str) -> str:
        if not isinstance(txt, str):
            return ""
        nfkd = unicodedata.normalize("NFKD", txt)
        sin_tildes = "".join([c for c in nfkd if not unicodedata.combining(c)])
        tokens = sin_tildes.upper().split()
        return " ".join(tokens)

    def filtrar_por_nombre(self, nombre_busqueda: str):
        objetivo = self.__normalizar_nombre(nombre_busqueda)
        estudiantes = self.leer()
        for est in estudiantes:
            nombre = self.__normalizar_nombre(f"{est.get('nombre','')} {est.get('apellido','')}")
            if nombre == objetivo:
                bd = est.get("bd")
                consecutivo = int(est.get("consecutivo", 0))
                return (est, bd, consecutivo)
        return None

