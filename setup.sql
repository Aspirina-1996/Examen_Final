CREATE TABLE IF NOT EXISTS ExamenFinal_query (
    id INTEGER PRIMARY KEY,
    mensaje  TEXT NOT NULL,
    mision_1 TEXT NOT NULL,
    mision_2 TEXT NOT NULL,
    mision_3 TEXT NOT NULL
);

-- Para n = 1017  =>  1017 % 42 = 9  =>  pk = 9 + 1 = 10
INSERT INTO ExamenFinal_query (id, mensaje, mision_1, mision_2, mision_3)
VALUES
(10,
 '   hola   MUndo,  pyhton   es   GENIAL!!!  ',
 'Reemplazar ''pyhton'' por ''python''.',
 'Eliminar espacios duplicados y normalizar signos de puntuación.',
 'Capitalizar la primera letra (estilo oración).'
)
ON CONFLICT(id) DO UPDATE SET
  mensaje=excluded.mensaje,
  mision_1=excluded.mision_1,
  mision_2=excluded.mision_2,
  mision_3=excluded.mision_3;
