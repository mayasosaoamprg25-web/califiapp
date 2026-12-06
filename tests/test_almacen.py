# test_almacen.py - Pruebas de almacen.py (HU-07 guardar/cargar, HU-09 CSV, datos de ejemplo)
# Se ejecutan desde la carpeta califiapp con:
#     python -m unittest discover -s tests -v
import csv
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))

from almacen import guardar_datos, cargar_datos, exportar_csv, RUTA_DATOS, RUTA_EJEMPLO
from almacen import nombre_reporte, ruta_reporte

# Archivos SOLO para las pruebas: así nunca tocamos los datos reales del grupo.
RUTA_PRUEBA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "datos_prueba.json")
RUTA_CSV_PRUEBA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reporte_prueba.csv")


class HU07GuardarYCargar(unittest.TestCase):

    def tearDown(self):
        # Se ejecuta al terminar CADA prueba: borra el archivo de prueba.
        if os.path.exists(RUTA_PRUEBA):
            os.remove(RUTA_PRUEBA)

    def test_guardar_y_cargar_los_mismos_datos(self):
        alumnos = ["Ana López", "Íñigo Muñoz"]
        calificaciones = {"Inglés": {"Ana López": [8.0, 9.5, 10.0]}}
        guardar_datos(RUTA_PRUEBA, alumnos, calificaciones)
        datos = cargar_datos(RUTA_PRUEBA)
        self.assertEqual(datos["alumnos"], ["Ana López", "Íñigo Muñoz"])
        self.assertEqual(datos["calificaciones"], {"Inglés": {"Ana López": [8.0, 9.5, 10.0]}})

    def test_guardar_y_cargar_matriculas(self):
        guardar_datos(RUTA_PRUEBA, ["Ana López"], {}, {"Ana López": "A123"})
        datos = cargar_datos(RUTA_PRUEBA)
        self.assertEqual(datos["matriculas"], {"Ana López": "A123"})

    def test_archivo_anterior_sin_matriculas_sigue_cargando(self):
        guardar_datos(RUTA_PRUEBA, ["Ana López"], {})
        datos = cargar_datos(RUTA_PRUEBA)
        self.assertEqual(datos.get("matriculas", {}), {})

    def test_guardar_y_cargar_grupos_y_especialidades(self):
        guardar_datos(RUTA_PRUEBA, ["Ana López"], {}, {}, {"Ana López": "3AM"},
                      {"Ana López": "Programación"})
        datos = cargar_datos(RUTA_PRUEBA)
        self.assertEqual(datos["grupos"], {"Ana López": "3AM"})
        self.assertEqual(datos["especialidades"], {"Ana López": "Programación"})

    def test_guardar_y_cargar_materias(self):
        materias = {"Inglés": ["Ana López"]}
        guardar_datos(RUTA_PRUEBA, ["Ana López"], {}, {}, {}, {}, materias)
        datos = cargar_datos(RUTA_PRUEBA)
        self.assertEqual(datos["materias"], {"Inglés": ["Ana López"]})

    def test_guardar_y_cargar_la_clave(self):
        clave = {"sal": "ab12", "hash": "cd34"}
        guardar_datos(RUTA_PRUEBA, ["Ana López"], {}, {}, {}, {}, {}, clave)
        datos = cargar_datos(RUTA_PRUEBA)
        self.assertEqual(datos["clave"], {"sal": "ab12", "hash": "cd34"})

    def test_archivo_sin_clave_sigue_cargando(self):
        guardar_datos(RUTA_PRUEBA, ["Ana López"], {})
        datos = cargar_datos(RUTA_PRUEBA)
        self.assertEqual(datos.get("clave", {}), {})

    def test_archivo_sin_materias_sigue_cargando(self):
        guardar_datos(RUTA_PRUEBA, ["Ana López"], {})
        datos = cargar_datos(RUTA_PRUEBA)
        self.assertEqual(datos.get("materias", {}), {})

    def test_archivo_sin_grupos_sigue_cargando(self):
        guardar_datos(RUTA_PRUEBA, ["Ana López"], {})
        datos = cargar_datos(RUTA_PRUEBA)
        self.assertEqual(datos.get("grupos", {}), {})

    def test_cargar_si_el_archivo_no_existe(self):
        datos = cargar_datos(RUTA_PRUEBA)
        self.assertEqual(datos, {"alumnos": [], "calificaciones": {}})

    def test_cargar_archivo_danado(self):
        with open(RUTA_PRUEBA, "w", encoding="utf-8") as archivo:
            archivo.write("esto no es JSON {")
        self.assertIsNone(cargar_datos(RUTA_PRUEBA))


class HU09ExportarCSV(unittest.TestCase):

    def tearDown(self):
        if os.path.exists(RUTA_CSV_PRUEBA):
            os.remove(RUTA_CSV_PRUEBA)

    def test_exporta_encabezado_y_filas(self):
        filas = [["Beto Díaz", 3.0, 5.0, 4.0, 4.0, "REPROBADO"]]
        self.assertTrue(exportar_csv(RUTA_CSV_PRUEBA, ["Alumno", "Promedio"], filas))
        with open(RUTA_CSV_PRUEBA, "r", encoding="utf-8-sig", newline="") as archivo:
            renglones = list(csv.reader(archivo))
        self.assertEqual(renglones[0], ["Alumno", "Promedio"])
        self.assertEqual(renglones[1], ["Beto Díaz", "3.0", "5.0", "4.0", "4.0", "REPROBADO"])

    def test_el_archivo_lleva_la_marca_para_excel(self):
        exportar_csv(RUTA_CSV_PRUEBA, ["Alumno"], [["Íñigo Muñoz"]])
        with open(RUTA_CSV_PRUEBA, "rb") as archivo:
            primeros_bytes = archivo.read(3)
        self.assertEqual(primeros_bytes, b"\xef\xbb\xbf")


class ReportePorGrupoYMateria(unittest.TestCase):

    def test_el_nombre_del_reporte_lleva_grupo_y_materia(self):
        self.assertEqual(nombre_reporte("3AM", "Matemáticas"), "reporte_3AM_Matemáticas.csv")

    def test_el_nombre_del_reporte_no_lleva_espacios_ni_simbolos(self):
        self.assertEqual(nombre_reporte("3AM", "Programación Web / II"),
                         "reporte_3AM_Programación_Web___II.csv")

    def test_cada_grupo_y_materia_tiene_su_propio_archivo(self):
        self.assertNotEqual(ruta_reporte("3AM", "Inglés"), ruta_reporte("3BM", "Inglés"))
        self.assertNotEqual(ruta_reporte("3AM", "Inglés"), ruta_reporte("3AM", "Física"))


class DatosDeEjemplo(unittest.TestCase):

    def test_los_datos_de_ejemplo_son_validos(self):
        datos = cargar_datos(RUTA_EJEMPLO)
        self.assertIsNotNone(datos)
        self.assertEqual(len(datos["alumnos"]), 8)
        self.assertGreater(len(datos["calificaciones"]), 0)
        for materia in datos["calificaciones"]:
            for nombre in datos["calificaciones"][materia]:
                self.assertIn(nombre, datos["materias"][materia])
                parciales = datos["calificaciones"][materia][nombre]
                self.assertEqual(len(parciales), 3)
                for calificacion in parciales:
                    self.assertTrue(0 <= calificacion <= 10)

    def test_todos_los_alumnos_de_ejemplo_tienen_grupo_y_materia(self):
        datos = cargar_datos(RUTA_EJEMPLO)
        inscritos = []
        for materia in datos["materias"]:
            inscritos = inscritos + datos["materias"][materia]
        for nombre in datos["alumnos"]:
            self.assertIn(nombre, datos["grupos"])
            self.assertIn(nombre, inscritos)

    def test_ejemplo_y_reales_son_archivos_distintos(self):
        self.assertNotEqual(RUTA_EJEMPLO, RUTA_DATOS)


if __name__ == "__main__":
    unittest.main(verbosity=2)
