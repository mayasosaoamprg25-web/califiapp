# almacen.py - Guardar y cargar los datos de CalifiApp (HU-07)
# Es el ÚNICO archivo de CalifiApp que toca el disco.
import csv
import json
import os

# La ruta se arma desde la carpeta de este archivo (src), no desde
# la carpeta donde abriste PowerShell: así siempre encuentra data/.
CARPETA_SRC = os.path.dirname(os.path.abspath(__file__))
RUTA_DATOS = os.path.join(CARPETA_SRC, "..", "data", "califiapp.json")
CARPETA_DATOS = os.path.join(CARPETA_SRC, "..", "data")
RUTA_EJEMPLO = os.path.join(CARPETA_SRC, "..", "data", "ejemplo_grupo.json")


def datos_vacios():
    return {"alumnos": [], "calificaciones": {}}


def guardar_datos(ruta, alumnos, calificaciones, matriculas=None,
                  grupos=None, especialidades=None, materias=None, clave=None):
    # HU-12 a HU-15: son opcionales para no romper archivos anteriores
    if matriculas is None:
        matriculas = {}
    if grupos is None:
        grupos = {}
    if especialidades is None:
        especialidades = {}
    if materias is None:
        materias = {}
    if clave is None:
        clave = {}
    datos = {"alumnos": alumnos, "calificaciones": calificaciones,
             "matriculas": matriculas, "grupos": grupos,
             "especialidades": especialidades, "materias": materias, "clave": clave}
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, ensure_ascii=False, indent=2)


def cargar_datos(ruta):
    if not os.path.exists(ruta):
        return datos_vacios()
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except json.JSONDecodeError:
        return None


# HU-09 Un reporte por grupo y materia: reporte_3AM_Matematicas.csv
def limpiar_para_archivo(texto):
    resultado = ""
    for letra in texto.strip():
        resultado = resultado + (letra if letra.isalnum() else "_")
    return resultado


def nombre_reporte(grupo, materia):
    return "reporte_" + limpiar_para_archivo(grupo) + "_" + limpiar_para_archivo(materia) + ".csv"


def ruta_reporte(grupo, materia):
    return os.path.join(CARPETA_DATOS, nombre_reporte(grupo, materia))


# HU-09 Exportar el reporte a CSV (Excel lo abre con doble clic)
def exportar_csv(ruta, encabezado, filas):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    try:
        with open(ruta, "w", encoding="utf-8-sig", newline="") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(encabezado)
            escritor.writerows(filas)
        return True
    except PermissionError:
        return False
