# create_db.py
import sqlite3
import os

BASE = os.path.dirname(__file__)
DB_PATH = os.path.join(BASE, "examen2.db")

con = sqlite3.connect(DB_PATH)
cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS ExamenFinal_query (
    id INTEGER PRIMARY KEY,
    mensaje TEXT NOT NULL,
    mision_1 TEXT NOT NULL,
    mision_2 TEXT NOT NULL,
    mision_3 TEXT NOT NULL
)
""")

# Mensaje con errores "controlados" para probar
mensaje = "   hola   MUndo,  pyhton   es   GENIAL!!!  "
m1 = "Reemplazar 'pyhton' por 'python'."
m2 = "Eliminar espacios repetidos y normalizar signos de puntuación."
m3 = "Capitalizar la primera letra de la frase."

# Inserta o reemplaza el id 10 (pk para consecutivo 1017)
cur.execute("""
INSERT INTO ExamenFinal_query (id, mensaje, mision_1, mision_2, mision_3)
VALUES (?, ?, ?, ?, ?)
ON CONFLICT(id) DO UPDATE SET
  mensaje=excluded.mensaje,
  mision_1=excluded.mision_1,
  mision_2=excluded.mision_2,
  mision_3=excluded.mision_3
""", (10, mensaje, m1, m2, m3))

con.commit()
con.close()
print("Base creada / actualizada correctamente en", DB_PATH)
