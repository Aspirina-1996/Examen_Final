# main.py
import os
import sqlite3

from lector_json import LectorJSON
from mision import Mision, MisionError


def f(n: int) -> int:
    return (int(n) % 42) + 1



def consultar_bd_por_n(db_path: str, n: int):
    pk = f(int(n))
    print(f"pk = f({n}) = ({n} % 42) + 1 = {pk}")

    with sqlite3.connect(db_path) as con:
        cur = con.cursor()
        row = cur.execute(
            "SELECT mensaje, mision_1, mision_2, mision_3 FROM ExamenFinal_query WHERE id = ?",
            (pk,)
        ).fetchone()

    if not row:
        raise ValueError("No existe el registro en la tabla ExamenFinal_query para esa pk.")
    return pk, row


def main():
    # --- Rutas relativas a este archivo ---
    base_dir = os.path.dirname(__file__)
    db_path = os.path.join(base_dir, "ExamenFinal.db")
    json_nombre = "archivo1.json"

    try:
        # 1) Leer JSON y mostrar TODA la información (Instrucción 2)
        lector = LectorJSON(json_nombre)
        estudiantes = lector.leer()
        print(f"Total estudiantes: {len(estudiantes)}")
        print("Listado completo de estudiantes:")
        # si la clase tiene mostrar_todos(), úsala; si no, muestra 3 de ejemplo
        if hasattr(lector, "mostrar_todos"):
            lector.mostrar_todos()
        else:
            for est in estudiantes[:3]:
                nom = est.get("nombre", "")
                ape = est.get("apellido", "")
                mostrado = (LectorJSON.limpiar_nombre_apellido(nom, ape)
                            if hasattr(LectorJSON, "limpiar_nombre_apellido")
                            else f"{nom} {ape}")
                bd = est.get("bd", "")
                cons = est.get("consecutivo", "")
                print(f"  -> {mostrado} | bd={bd} | consecutivo={cons}")

        # 2) Filtrar por tu nombre (Instrucción 2)
        buscado = "ASHLEY IRINA NUÑEZ CESPEDES"
        encontrado = lector.filtrar_por_nombre(buscado)

        # Fallback por consecutivo (1017) si no lo encuentra por nombre
        if not encontrado:
            for est in estudiantes:
                try:
                    if int(est.get("consecutivo", 0)) == 1017:
                        encontrado = (est, est.get("bd"), int(est.get("consecutivo")))
                        break
                except Exception:
                    pass

        if not encontrado:
            raise ValueError("No se encontró el registro del estudiante buscado en el JSON.")

        reg, bd, consecutivo = encontrado

        # Mostrar nombre limpio (desofuscado) si la clase lo ofrece
        if hasattr(LectorJSON, "limpiar_nombre_apellido"):
            nombre_mostrado = LectorJSON.limpiar_nombre_apellido(reg.get("nombre", ""), reg.get("apellido", ""))
        else:
            nombre_mostrado = f"{reg.get('nombre','')} {reg.get('apellido','')}"
        print(f"\nEncontrado: {nombre_mostrado}  | bd={bd}  | consecutivo={consecutivo}")

        # 3) Usar OTRA FUNCIÓN para calcular pk y consultar la BD (Instrucción 3)
        if not os.path.exists(db_path):
            raise FileNotFoundError(f"No se encontró la base de datos: {db_path}")

        pk, (mensaje, m1, m2, m3) = consultar_bd_por_n(db_path, consecutivo)

        print("\nFrase original de la BD (con errores controlados):")
        print(mensaje)
        print("\nMisiones:")
        print("  1.", m1)
        print("  2.", m2)
        print("  3.", m3)

        # 4) Resolver el acertijo con la clase Mision (Instrucción 4)
        instrucciones = {"m1": m1, "m2": m2, "m3": m3}
        m = Mision(mensaje, instrucciones)
        corregida, funciones = m.resolver()

        print("\nFrase corregida:")
        print(corregida)
        print("\nFunciones de cadena utilizadas:")
        for fx in funciones:
            print(" -", fx)

    except MisionError as me:
        print("Error de misiones:", me)
    except sqlite3.Error as dbe:
        print("Error de base de datos:", dbe)
    except FileNotFoundError as fnf:
        print("Error de archivo:", fnf)
    except ValueError as ve:
        print("Error de validación:", ve)
    except Exception as e:
        print("Error inesperado:", e)


if __name__ == "__main__":
    main()
