# test_calificaciones.py - Cada criterio de aceptación es una prueba
# Se ejecutan desde la carpeta califiapp con:
#     python -m unittest discover -s tests -v
import os
import sys
import unittest

# Permite importar src/calificaciones.py aunque las pruebas vivan en tests/
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))

from calificaciones import *


class HU01RegistrarAlumnos(unittest.TestCase):

    def test_registrar_alumno_valido(self):
        alumnos = []
        self.assertTrue(registrar_alumno(alumnos, "Ana López"))
        self.assertEqual(alumnos, ["Ana López"])

    def test_no_registrar_nombre_vacio(self):
        alumnos = []
        self.assertFalse(registrar_alumno(alumnos, "   "))
        self.assertEqual(len(alumnos), 0)

    def test_limite_30_alumnos(self):
        alumnos = ["Alumno"] * 30
        self.assertFalse(registrar_alumno(alumnos, "Luis"))
        self.assertEqual(len(alumnos), 30)

    def test_no_registrar_nombre_repetido(self):
        alumnos = ["Ana López"]
        self.assertFalse(registrar_alumno(alumnos, "Ana López"))
        self.assertFalse(registrar_alumno(alumnos, "ana lópez"))
        self.assertEqual(len(alumnos), 1)


class HU02CapturarCalificaciones(unittest.TestCase):

    def test_calificacion_valida(self):
        self.assertEqual(validar_calificacion("8.5"), 8.5)
        self.assertEqual(validar_calificacion("0"), 0)
        self.assertEqual(validar_calificacion("10"), 10)

    def test_calificacion_fuera_de_rango(self):
        self.assertIsNone(validar_calificacion("11"))
        self.assertIsNone(validar_calificacion("-1"))

    def test_calificacion_no_numerica(self):
        self.assertIsNone(validar_calificacion("ocho"))


class HU03PromedioYEstatus(unittest.TestCase):

    def test_promedio_un_decimal(self):
        self.assertEqual(calcular_promedio([7, 8, 8]), 7.7)

    def test_estatus_aprobado_en_6(self):
        self.assertEqual(obtener_estatus(6.0), "APROBADO")

    def test_estatus_reprobado(self):
        self.assertEqual(obtener_estatus(5.9), "REPROBADO")


class HU04ReporteDelGrupo(unittest.TestCase):

    def test_fila_reporte(self):
        self.assertEqual(fila_reporte("Ana", 8.0), "Ana | 8.0 | APROBADO")

    def test_promedio_grupal(self):
        self.assertEqual(promedio_grupal([8.0, 6.0, 7.0]), 7.0)

    def test_promedio_grupal_sin_alumnos(self):
        self.assertEqual(promedio_grupal([]), 0.0)


class HU05ListaDelGrupo(unittest.TestCase):

    def test_lista_en_orden_alfabetico(self):
        alumnos = ["Luis Pérez", "ana López", "Carla Ruiz"]
        self.assertEqual(lista_ordenada(alumnos), ["ana López", "Carla Ruiz", "Luis Pérez"])

    def test_lista_original_no_cambia(self):
        alumnos = ["Luis Pérez", "Ana López"]
        lista_ordenada(alumnos)
        self.assertEqual(alumnos, ["Luis Pérez", "Ana López"])

    def test_linea_de_la_lista(self):
        self.assertEqual(linea_lista(1, "Ana López"), "1. Ana López")


class HU06ConsultarAlumno(unittest.TestCase):

    def test_buscar_sin_importar_mayusculas(self):
        alumnos = ["Ana López", "Luis Pérez"]
        self.assertEqual(buscar_alumno(alumnos, " luis pérez "), "Luis Pérez")

    def test_buscar_alumno_que_no_existe(self):
        self.assertIsNone(buscar_alumno(["Ana López"], "Pedro"))


class HU02DefectoCapturaRepetida(unittest.TestCase):

    def test_solo_los_que_no_tienen_calificaciones(self):
        alumnos = ["Ana López", "Luis Pérez", "Carla Ruiz"]
        calificaciones = {"Ana López": [8.0, 9.0, 10.0]}
        self.assertEqual(alumnos_sin_calificar(alumnos, calificaciones),
                         ["Luis Pérez", "Carla Ruiz"])

    def test_todos_calificados_regresa_lista_vacia(self):
        alumnos = ["Ana López"]
        calificaciones = {"Ana López": [8.0, 9.0, 10.0]}
        self.assertEqual(alumnos_sin_calificar(alumnos, calificaciones), [])


class HU08AlumnosEnRiesgo(unittest.TestCase):

    def test_solo_aparecen_los_reprobados(self):
        calificaciones = {"Ana López": [8.0, 8.0, 8.0],
                          "Luis Pérez": [5.0, 5.0, 6.0]}
        self.assertEqual(alumnos_en_riesgo(calificaciones), [("Luis Pérez", 5.3)])

    def test_del_promedio_mas_bajo_al_mas_alto(self):
        calificaciones = {"Carla Ruiz": [5.0, 5.0, 5.0],
                          "Beto Díaz": [2.0, 3.0, 4.0]}
        self.assertEqual(alumnos_en_riesgo(calificaciones),
                         [("Beto Díaz", 3.0), ("Carla Ruiz", 5.0)])

    def test_nadie_en_riesgo(self):
        calificaciones = {"Ana López": [6.0, 6.0, 6.0]}
        self.assertEqual(alumnos_en_riesgo(calificaciones), [])


class HU09FilasDelReporte(unittest.TestCase):

    def test_cada_fila_tiene_seis_columnas(self):
        calificaciones = {"Ana López": [8.0, 9.0, 10.0]}
        self.assertEqual(filas_reporte(calificaciones),
                         [["Ana López", 8.0, 9.0, 10.0, 9.0, "APROBADO"]])

    def test_filas_de_menor_a_mayor_promedio(self):
        calificaciones = {"Carla Ruiz": [9.0, 10.0, 9.5],
                          "Beto Díaz": [3.0, 5.0, 4.0]}
        filas = filas_reporte(calificaciones)
        self.assertEqual(filas[0][0], "Beto Díaz")
        self.assertEqual(filas[1][0], "Carla Ruiz")


class HU10EstadisticasDelGrupo(unittest.TestCase):

    def test_porcentaje_de_aprobacion(self):
        self.assertEqual(porcentaje_aprobacion(3, 4), 75.0)
        self.assertEqual(porcentaje_aprobacion(1, 3), 33.3)

    def test_porcentaje_sin_alumnos(self):
        self.assertEqual(porcentaje_aprobacion(0, 0), 0.0)

    def test_estadisticas_del_grupo(self):
        calificaciones = {"Ana López": [8.0, 8.0, 8.0], "Beto Díaz": [3.0, 5.0, 4.0],
                          "Carla Ruiz": [9.0, 10.0, 9.5], "Luis Pérez": [5.0, 5.0, 6.0]}
        datos = estadisticas(calificaciones)
        self.assertEqual(datos["total"], 4)
        self.assertEqual(datos["aprobados"], 2)
        self.assertEqual(datos["reprobados"], 2)
        self.assertEqual(datos["porcentaje"], 50.0)
        self.assertEqual(datos["mas_bajo"], ["Beto Díaz", 4.0])
        self.assertEqual(datos["mas_alto"], ["Carla Ruiz", 9.5])


class HU11CorregirCalificacion(unittest.TestCase):

    def test_corrige_el_parcial_indicado(self):
        calificaciones = {"Luis Pérez": [3.0, 5.0, 4.0]}
        self.assertTrue(corregir_calificacion(calificaciones, "Luis Pérez", "1", "8"))
        self.assertEqual(calificaciones["Luis Pérez"], [8.0, 5.0, 4.0])

    def test_no_corrige_un_parcial_que_no_existe(self):
        calificaciones = {"Luis Pérez": [3.0, 5.0, 4.0]}
        self.assertFalse(corregir_calificacion(calificaciones, "Luis Pérez", "4", "8"))
        self.assertEqual(calificaciones["Luis Pérez"], [3.0, 5.0, 4.0])

    def test_no_corrige_con_calificacion_invalida(self):
        calificaciones = {"Luis Pérez": [3.0, 5.0, 4.0]}
        self.assertFalse(corregir_calificacion(calificaciones, "Luis Pérez", "2", "11"))
        self.assertEqual(calificaciones["Luis Pérez"], [3.0, 5.0, 4.0])


class HU12BuscarPorMatricula(unittest.TestCase):

    def test_busca_sin_importar_mayusculas_ni_espacios(self):
        matriculas = {"Ana López": "A123", "Luis Pérez": "B456"}
        self.assertEqual(buscar_por_matricula(matriculas, " b456 "), "Luis Pérez")

    def test_matricula_que_no_existe(self):
        self.assertIsNone(buscar_por_matricula({"Ana López": "A123"}, "Z999"))
        self.assertIsNone(buscar_por_matricula({"Ana López": "A123"}, "   "))

    def test_registra_matricula_valida(self):
        matriculas = {}
        self.assertTrue(registrar_matricula(["Ana López"], matriculas, "Ana López", " A123 "))
        self.assertEqual(matriculas, {"Ana López": "A123"})

    def test_no_registra_matricula_vacia(self):
        matriculas = {}
        self.assertFalse(registrar_matricula(["Ana López"], matriculas, "Ana López", "  "))
        self.assertEqual(matriculas, {})

    def test_no_registra_matricula_repetida_de_otro_alumno(self):
        matriculas = {"Ana López": "A123"}
        alumnos = ["Ana López", "Luis Pérez"]
        self.assertFalse(registrar_matricula(alumnos, matriculas, "Luis Pérez", "a123"))
        self.assertNotIn("Luis Pérez", matriculas)

    def test_no_registra_matricula_a_alumno_inexistente(self):
        matriculas = {}
        self.assertFalse(registrar_matricula(["Ana López"], matriculas, "Pedro", "P1"))
        self.assertEqual(alumnos_sin_matricula(["Ana López"], matriculas), ["Ana López"])


class HU13GrupoYEspecialidad(unittest.TestCase):

    def test_registra_y_normaliza_grupo_y_especialidad(self):
        grupos, especialidades = {}, {}
        self.assertTrue(registrar_grupo(["Ana López"], grupos, especialidades,
                                        "Ana López", " 3am ", "programación"))
        self.assertEqual(grupos, {"Ana López": "3AM"})
        self.assertEqual(especialidades, {"Ana López": "Programación"})

    def test_no_registra_si_falta_grupo_o_especialidad(self):
        grupos, especialidades = {}, {}
        self.assertFalse(registrar_grupo(["Ana López"], grupos, especialidades,
                                         "Ana López", "", "Programación"))
        self.assertFalse(registrar_grupo(["Ana López"], grupos, especialidades,
                                         "Ana López", "3AM", "  "))
        self.assertEqual(grupos, {})

    def test_no_registra_grupo_a_alumno_inexistente(self):
        grupos, especialidades = {}, {}
        self.assertFalse(registrar_grupo(["Ana López"], grupos, especialidades,
                                         "Pedro", "3AM", "Programación"))

    def test_limite_30_por_grupo(self):
        grupos = {"Alumno " + str(i): "3AM" for i in range(30)}
        self.assertTrue(grupo_lleno(grupos, "3am"))
        self.assertFalse(grupo_lleno(grupos, "3BM"))
        alumnos = list(grupos) + ["Luis Pérez"]
        self.assertFalse(registrar_grupo(alumnos, grupos, {}, "Luis Pérez", "3AM", "Programación"))
        self.assertTrue(registrar_grupo(alumnos, grupos, {}, "Luis Pérez", "3BM", "Programación"))

    def test_alumno_de_grupo_lleno_puede_cambiar_su_especialidad(self):
        grupos = {"Alumno " + str(i): "3AM" for i in range(30)}
        self.assertTrue(registrar_grupo(list(grupos), grupos, {}, "Alumno 0", "3AM", "Contabilidad"))

    def test_contar_grupo(self):
        grupos = {"Ana López": "3AM", "Luis Pérez": "3AM", "Carla Ruiz": "3BM"}
        self.assertEqual(contar_grupo(grupos, "3am"), 2)

    def test_alumnos_agrupados_y_en_orden_alfabetico(self):
        alumnos = ["Luis Pérez", "Ana López", "Carla Ruiz", "Pedro"]
        grupos = {"Luis Pérez": "3AM", "Ana López": "3AM", "Carla Ruiz": "3BM"}
        especialidades = {"Luis Pérez": "Programación", "Ana López": "Programación",
                          "Carla Ruiz": "Contabilidad"}
        self.assertEqual(alumnos_por_grupo(alumnos, grupos, especialidades),
                         [("3AM", "Programación", ["Ana López", "Luis Pérez"]),
                          ("3BM", "Contabilidad", ["Carla Ruiz"]),
                          ("SIN GRUPO", "Sin especialidad", ["Pedro"])])
        self.assertEqual(alumnos_por_grupo(alumnos, grupos, especialidades, "3bm"),
                         [("3BM", "Contabilidad", ["Carla Ruiz"])])


class HU14AlumnosPorMateria(unittest.TestCase):

    def test_inscribe_alumno_y_normaliza_la_materia(self):
        materias = {}
        self.assertTrue(inscribir_en_materia(["Ana López"], materias, "Ana López", " matemáticas "))
        self.assertEqual(materias, {"Matemáticas": ["Ana López"]})

    def test_no_inscribe_con_materia_vacia_o_alumno_inexistente(self):
        materias = {}
        self.assertFalse(inscribir_en_materia(["Ana López"], materias, "Ana López", "   "))
        self.assertFalse(inscribir_en_materia(["Ana López"], materias, "Pedro", "Inglés"))
        self.assertEqual(materias, {})

    def test_no_inscribe_dos_veces_al_mismo_alumno(self):
        materias = {}
        alumnos = ["Ana López"]
        self.assertTrue(inscribir_en_materia(alumnos, materias, "Ana López", "Inglés"))
        self.assertFalse(inscribir_en_materia(alumnos, materias, "Ana López", "inglés"))
        self.assertEqual(materias, {"Inglés": ["Ana López"]})

    def test_mayusculas_distintas_son_la_misma_materia(self):
        materias = {}
        alumnos = ["Ana López", "Luis Pérez"]
        inscribir_en_materia(alumnos, materias, "Ana López", "Inglés")
        inscribir_en_materia(alumnos, materias, "Luis Pérez", "inglés")
        self.assertEqual(materias, {"Inglés": ["Ana López", "Luis Pérez"]})

    def test_un_alumno_puede_estar_en_varias_materias(self):
        materias = {}
        alumnos = ["Ana López"]
        self.assertTrue(inscribir_en_materia(alumnos, materias, "Ana López", "Inglés"))
        self.assertTrue(inscribir_en_materia(alumnos, materias, "Ana López", "Física"))
        self.assertEqual(materias_de_alumno(materias, "Ana López"), ["Física", "Inglés"])

    def test_alumnos_de_una_materia_en_orden_alfabetico(self):
        materias = {"Inglés": ["Luis Pérez", "ana López"], "Física": ["Carla Ruiz"]}
        self.assertEqual(alumnos_de_materia(materias, " inglés "), ["ana López", "Luis Pérez"])
        self.assertEqual(alumnos_de_materia(materias, "Química"), [])

    def test_materias_registradas_en_orden(self):
        materias = {"Inglés": ["Ana López"], "Física": ["Luis Pérez"]}
        self.assertEqual(materias_registradas(materias), ["Física", "Inglés"])


class HU14CalificacionesPorGrupoYMateria(unittest.TestCase):

    def setUp(self):
        self.grupos = {"Ana López": "3AM", "Luis Pérez": "3AM", "Carla Ruiz": "3BM"}
        self.materias = {"Inglés": ["Luis Pérez", "Ana López", "Carla Ruiz"],
                         "Física": ["Carla Ruiz"]}

    def test_grupos_registrados_sin_repetir(self):
        self.assertEqual(grupos_registrados(self.grupos), ["3AM", "3BM"])

    def test_alumnos_de_un_grupo_y_materia(self):
        self.assertEqual(alumnos_de_grupo_materia(self.grupos, self.materias, "3am", "inglés"),
                         ["Ana López", "Luis Pérez"])
        self.assertEqual(alumnos_de_grupo_materia(self.grupos, self.materias, "3AM", "Física"), [])
        self.assertEqual(alumnos_de_grupo_materia(self.grupos, self.materias, "3AM", "Química"), [])

    def test_materias_que_tiene_un_grupo(self):
        self.assertEqual(materias_del_grupo(self.grupos, self.materias, "3AM"), ["Inglés"])
        self.assertEqual(materias_del_grupo(self.grupos, self.materias, "3BM"), ["Física", "Inglés"])

    def test_calificaciones_de_la_materia_solo_de_esos_alumnos(self):
        calificaciones = {"Inglés": {"Ana López": [8.0, 8.0, 8.0], "Carla Ruiz": [9.0, 9.0, 9.0]},
                          "Física": {"Ana López": [5.0, 5.0, 5.0]}}
        self.assertEqual(calificaciones_de(calificaciones, ["Ana López", "Luis Pérez"], "Inglés"),
                         {"Ana López": [8.0, 8.0, 8.0]})
        self.assertEqual(calificaciones_de(calificaciones, ["Ana López"], "Química"), {})

    def test_el_mismo_alumno_tiene_calificaciones_distintas_por_materia(self):
        calificaciones = {"Inglés": {"Ana López": [10.0, 10.0, 10.0]},
                          "Física": {"Ana López": [5.0, 5.0, 5.0]}}
        self.assertEqual(alumnos_en_riesgo(calificaciones_de(calificaciones, ["Ana López"], "Inglés")), [])
        self.assertEqual(alumnos_en_riesgo(calificaciones_de(calificaciones, ["Ana López"], "Física")),
                         [("Ana López", 5.0)])

    def test_migra_calificaciones_del_formato_anterior(self):
        materias = {"Inglés": ["Ana López"], "Física": ["Luis Pérez"], "Química": ["Luis Pérez"]}
        viejas = {"Ana López": [8.0, 9.0, 10.0], "Luis Pérez": [5.0, 5.0, 5.0]}
        nuevas = migrar_calificaciones(viejas, materias)
        self.assertEqual(nuevas["Inglés"], {"Ana López": [8.0, 9.0, 10.0]})
        self.assertEqual(nuevas["General"], {"Luis Pérez": [5.0, 5.0, 5.0]})
        self.assertIn("Luis Pérez", materias["General"])

    def test_el_formato_nuevo_no_se_migra(self):
        nuevas = {"Inglés": {"Ana López": [8.0, 9.0, 10.0]}}
        self.assertEqual(migrar_calificaciones(nuevas, {}), nuevas)
        self.assertEqual(migrar_calificaciones({}, {}), {})


class HU15Contrasena(unittest.TestCase):

    def test_la_contrasena_correcta_entra(self):
        clave = crear_clave("secreta1")
        self.assertTrue(clave_correcta(clave, "secreta1"))

    def test_la_contrasena_incorrecta_no_entra(self):
        clave = crear_clave("secreta1")
        self.assertFalse(clave_correcta(clave, "Secreta1"))
        self.assertFalse(clave_correcta(clave, ""))

    def test_no_se_guarda_el_texto_de_la_contrasena(self):
        clave = crear_clave("secreta1")
        self.assertNotIn("secreta1", str(clave))

    def test_dos_claves_iguales_tienen_hash_distinto(self):
        self.assertNotEqual(crear_clave("secreta1")["hash"], crear_clave("secreta1")["hash"])

    def test_sin_clave_guardada_nadie_entra(self):
        self.assertFalse(clave_correcta({}, "secreta1"))

    def test_contrasena_de_minimo_4_caracteres(self):
        self.assertFalse(clave_valida("abc"))
        self.assertTrue(clave_valida("abcd"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
