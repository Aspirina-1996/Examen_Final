
Examen Final - Ajustado a requisitos

Estructura del proyecto (carpeta):
- main.py                -> Programa principal (usa LectorJSON, calcula pk, consulta BD, resuelve misiones).
- lector_json.py         -> Clase LectorJSON con atributos privados; lee JSON y filtra por nombre.
- mision.py              -> Clase Mision que aplica correcciones y devuelve frase corregida + funciones usadas.
- archivo1.json          -> Lista de estudiantes (incluye tu registro con consecutivo 1017 y bd 'examen2').
- examen2.db             -> Base SQLite con tabla ExamenFinal_query y registro id=10 (pk = (1017 % 42)+1).
- README.txt             -> Este archivo.

Cómo ejecutar:
1) python main.py

Cumplimiento (PDF de instrucciones):
- Nombre del proyecto: Examenfinal_Ashley_Nunez (carpeta original del ZIP).
- Clase LectorJSON con métodos leer() y filtrar_por_nombre().
- Función f(n) = (n % 42) + 1 (implementada en main.py).
- Conexión a base 'examen2.db' y consulta a tabla ExamenFinal_query por pk.
- Clase Mision que resuelve las tres misiones y lista funciones de cadena usadas.
- Manejo de errores con ValueError y excepciones generales.
