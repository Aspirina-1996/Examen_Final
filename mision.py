# mision.py
import re

class MisionError(ValueError):
    """Error controlado para fallas en misiones."""
    pass

class Mision:
    """
    Recibe:
      - mensaje (str): texto con errores controlados desde la BD.
      - instrucciones (dict): {"m1": str, "m2": str, "m3": str}

    Requisitos (Parte 4):
      - Implementar métodos para resolver las tres misiones.
      - Mostrar la frase corregida.
      - Listar las funciones de cadena de texto utilizadas.
      - Manejo de posibles errores con ValueError (aquí: MisionError).
    """

    def __init__(self, mensaje: str, instrucciones: dict):
        self._mensaje_inicial = mensaje if isinstance(mensaje, str) else ""
        self._instrucciones = instrucciones or {}
        self._funciones_usadas = []  # acumulador de funciones de cadena usadas

    # ---------- utilidades de "string" ----------
    @staticmethod
    def _colapsar_espacios(s: str) -> str:
        # re.sub para reducir espacios + .strip()
        return re.sub(r"\s+", " ", s).strip()

    @staticmethod
    def _normalizar_puntuacion(s: str) -> str:
        # Quitar repeticiones de ! o ?
        s = re.sub(r"([!?])\1{1,}", r"\1", s)          # "!!!" -> "!"
        # Quitar espacios antes de signos
        s = re.sub(r"\s+([,.:;!?])", r"\1", s)
        # Asegurar un espacio después de signos (excepto si ya hay o fin)
        s = re.sub(r"([,.:;!?])(?!\s|$)", r"\1 ", s)
        # Colapsa espacios otra vez
        return re.sub(r"\s+", " ", s).strip()

    @staticmethod
    def _capitalizar_primera(s: str) -> str:
        return s[:1].upper() + s[1:] if s else s

    # ---------- misiones explícitas ----------
    def mision_1_reemplazos(self, s: str) -> str:
        """
        Ej.: 'pyhton' -> 'python'
        Puedes añadir más pares si tu BD trae otros errores.
        """
        fixes = {
            "pyhton": "python",
        }
        # Aplicación case-insensitive manteniendo minúsculas de destino
        for mal, bien in fixes.items():
            nuevo = re.sub(re.escape(mal), bien, s, flags=re.IGNORECASE)
            if nuevo != s:
                self._funciones_usadas.append("re.sub() (reemplazo de texto)")
            s = nuevo
        return s

    def mision_2_espacios_y_puntuacion(self, s: str) -> str:
        """
        Eliminar espacios duplicados y normalizar signos de puntuación.
        """
        original = s
        s2 = self._colapsar_espacios(s)
        if s2 != original:
            self._funciones_usadas.append("re.sub('\\s+', ' ') + .strip()")
        s3 = self._normalizar_puntuacion(s2)
        if s3 != s2:
            self._funciones_usadas.append("normalización de puntuación (re)")
        return s3

    def mision_3_capitalizar(self, s: str) -> str:
        """
        Poner TODA la frase en minúsculas y luego
        capitalizar la primera letra (estilo oración).
        """
        original = s
        s = s.lower()
        if s != original:
            self._funciones_usadas.append(".lower() (minúsculas globales)")
        nuevo = s[:1].upper() + s[1:] if s else s
        if nuevo != s:
            self._funciones_usadas.append("capitalización inicial (sentence case)")
        return nuevo

    # ---------- orquestación ----------
    def resolver(self):
        if not self._mensaje_inicial:
            raise MisionError("El mensaje inicial está vacío o no es válido.")

        texto = self._mensaje_inicial

        # Validación mínima de instrucciones (no obligatorio, pero claro para el profe)
        if not {"m1", "m2", "m3"}.issubset(set(self._instrucciones.keys())):
            # No detenemos la ejecución, pero lo marcamos
            self._funciones_usadas.append("Advertencia: instrucciones incompletas (m1/m2/m3)")

        # Aplica las tres misiones en orden
        try:
            texto = self.mision_1_reemplazos(texto)
            texto = self.mision_2_espacios_y_puntuacion(texto)
            texto = self.mision_3_capitalizar(texto)
        except Exception as e:
            # Convertimos cualquier falla a ValueError controlado
            raise MisionError(f"Falla al resolver misiones: {e}")

        # ------ CORRECCIÓN AQUÍ ------
        return texto, self._funciones_usadas
