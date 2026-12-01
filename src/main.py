# ==============================================================
#  Proyecto Scrum: "CalifiApp" - Control de calificaciones
#  Submódulo 2: Aplica metodologías ágiles para el desarrollo de software
#  CBTIS 200 - 3AM PGR
#
#  Versión del Sprint 3 (Práctica guiada 10): HU-01 a HU-11.
#  La lógica vive en calificaciones.py, el disco solo lo toca
#  almacen.py (38 pruebas en total); aquí solo está el menú.
#  Ejecútalo desde la carpeta califiapp con:  python src/main.py
#  Modo de práctica (no guarda):  python src/main.py --ejemplo
#
#  Organización (una función por historia de usuario):
#    opcion_registrar()  -> HU-01     opcion_capturar()  -> HU-02
#    opcion_promedios()  -> HU-03     opcion_reporte()   -> HU-04
#    opcion_lista()      -> HU-05     opcion_consultar() -> HU-06
#    iniciar_datos() y guardar()      -> HU-07
#    opcion_riesgo()     -> HU-08     opcion_exportar()  -> HU-09
#    opcion_estadisticas() -> HU-10   opcion_corregir()  -> HU-11
#    opcion_buscar_matricula() y opcion_asignar_matricula() -> HU-12
#    opcion_ver_grupos() y opcion_asignar_grupo()           -> HU-13
#  El menú principal, main(), llama a cada una según la opción.
# ==============================================================

from calificaciones import (LIMITE_ALUMNOS, registrar_alumno, nombre_repetido, validar_calificacion,
                            calcular_promedio, obtener_estatus, fila_reporte,
                            promedio_grupal, lista_ordenada, linea_lista,
                            buscar_alumno, alumnos_sin_calificar,
                            alumnos_en_riesgo, ENCABEZADO_REPORTE, filas_reporte,
                            estadisticas, corregir_calificacion,
                            buscar_por_matricula, registrar_matricula, alumnos_sin_matricula,
                            LIMITE_TOTAL, normalizar_grupo, normalizar_especialidad,
                            contar_grupo, grupo_lleno, registrar_grupo, alumnos_por_grupo)
from almacen import RUTA_DATOS, guardar_datos, cargar_datos, RUTA_REPORTE, exportar_csv
from almacen import RUTA_EJEMPLO
import sys

NOMBRE_APP = "CalifiApp"
OBJETIVO = "Registrar y consultar las calificaciones de un grupo desde la consola"
PARCIALES = 3

alumnos = []          # HU-01: nombres de los alumnos del grupo
calificaciones = {}   # HU-02: nombre -> [parcial 1, parcial 2, parcial 3]
matriculas = {}       # HU-12: nombre -> matrícula
grupos = {}           # HU-13: nombre -> grupo (ej. 3AM)
especialidades = {}   # HU-13: nombre -> especialidad (ej. Programación)

# Modo ejemplo: python src/main.py --ejemplo (carga datos de práctica y NO guarda)
MODO_EJEMPLO = "--ejemplo" in sys.argv


# HU-01 Registrar alumnos (HU-13: cada alumno entra a un grupo y especialidad)
def opcion_registrar():
    print("\nREGISTRAR ALUMNOS (deja el nombre vacío para terminar)")
    while True:
        nombre = input("Nombre del alumno: ")
        if nombre.strip() == "":
            break
        if nombre_repetido(alumnos, nombre):
            print("  Ese alumno ya está registrado. Escribe otro nombre.")
            continue
        grupo = normalizar_grupo(input("  Grupo (ej. 3AM): "))
        especialidad = normalizar_especialidad(input("  Especialidad (ej. Programación): "))
        if grupo == "" or especialidad == "":
            print("  No registrado: el grupo y la especialidad son obligatorios.")
        elif grupo_lleno(grupos, grupo):
            print("  No registrado: el grupo", grupo, "ya tiene", LIMITE_ALUMNOS, "alumnos.")
        elif registrar_alumno(alumnos, nombre, LIMITE_TOTAL):
            nombre = nombre.strip()
            registrar_grupo(alumnos, grupos, especialidades, nombre, grupo, especialidad)
            print("  Registrado en", grupo, "-", especialidad + ".",
                  "Alumnos del grupo:", contar_grupo(grupos, grupo), "de", LIMITE_ALUMNOS)
            pedir_matricula(nombre)


# HU-02 Capturar calificaciones
def opcion_capturar():
    if len(alumnos) == 0:
        print("\nPrimero registra alumnos (opción 1).")
        return
    pendientes = alumnos_sin_calificar(alumnos, calificaciones)
    if len(pendientes) == 0:
        print("\nTodos los alumnos ya tienen sus calificaciones.")
        return
    print("\nCAPTURAR CALIFICACIONES (de 0 a 10)")
    for nombre in pendientes:
        parciales = []
        print("Alumno:", nombre)
        while len(parciales) < PARCIALES:
            texto = input("  Parcial " + str(len(parciales) + 1) + ": ")
            calificacion = validar_calificacion(texto)
            if calificacion is None:
                print("  Calificación no válida. Escribe un número de 0 a 10.")
            else:
                parciales.append(calificacion)
        calificaciones[nombre] = parciales


# Refactorización (Sprint 3): un solo lugar revisa si ya hay calificaciones.
# Antes este aviso estaba copiado en 5 opciones.
def sin_calificaciones():
    if len(calificaciones) == 0:
        print("\nPrimero captura calificaciones (opción 2).")
        return True
    return False


# Refactorización (PG7): un solo lugar calcula los promedios del grupo.
# Regresa una lista de parejas (nombre, promedio) de los alumnos
# que ya tienen calificaciones. La usan HU-03 y HU-04.
def promedios_del_grupo():
    resultado = []
    for nombre in alumnos:
        if nombre in calificaciones:
            promedio = calcular_promedio(calificaciones[nombre])
            resultado.append((nombre, promedio))
    return resultado


# HU-03 Calcular promedio y estatus
def opcion_promedios():
    if sin_calificaciones():
        return
    print("\nPROMEDIO Y ESTATUS")
    for nombre, promedio in promedios_del_grupo():
        print(" ", nombre, "->", promedio, obtener_estatus(promedio))


# HU-04 Mostrar reporte del grupo
def opcion_reporte():
    if sin_calificaciones():
        return
    print("\nREPORTE DEL GRUPO")
    print("-" * 50)
    print("Alumno | Promedio | Estatus")
    print("-" * 50)
    promedios = []
    for nombre, promedio in promedios_del_grupo():
        promedios.append(promedio)
        print(fila_reporte(nombre, promedio))
    print("-" * 50)
    print("Promedio grupal:", promedio_grupal(promedios))
    print("Total de alumnos en el reporte:", len(promedios))


# HU-05 Ver la lista del grupo
def opcion_lista():
    if len(alumnos) == 0:
        print("\nAún no hay alumnos registrados (opción 1).")
        return
    print("\nLISTA DEL GRUPO (orden alfabético)")
    print("-" * 50)
    numero = 1
    for nombre in lista_ordenada(alumnos):
        print(linea_lista(numero, nombre))
        numero = numero + 1
    print("-" * 50)
    print("Total:", len(alumnos), "alumnos")


# HU-06 Consultar a un alumno
def opcion_consultar():
    if len(alumnos) == 0:
        print("\nAún no hay alumnos registrados (opción 1).")
        return
    texto = input("\nNombre del alumno a consultar: ")
    nombre = buscar_alumno(alumnos, texto)
    if nombre is None:
        print("  No encontré a", texto.strip(), "en el grupo. Revisa la lista (opción 5).")
        return
    mostrar_alumno(nombre)


def mostrar_alumno(nombre):
    print("\nCONSULTA DE", nombre)
    if nombre in matriculas:
        print("  Matrícula:", matriculas[nombre])
    if nombre in grupos:
        print("  Grupo:", grupos[nombre], "-", especialidades[nombre])
    if nombre not in calificaciones:
        print("  Aún no tiene calificaciones (opción 2).")
        return
    parciales = calificaciones[nombre]
    numero = 1
    for calificacion in parciales:
        print("  Parcial " + str(numero) + ": " + str(calificacion))
        numero = numero + 1
    promedio = calcular_promedio(parciales)
    print("  Promedio:", promedio, obtener_estatus(promedio))


# HU-08 Ver alumnos en riesgo
def opcion_riesgo():
    if sin_calificaciones():
        return
    print("\nALUMNOS EN RIESGO (promedio menor a 6)")
    print("-" * 50)
    en_riesgo = alumnos_en_riesgo(calificaciones)
    for nombre, promedio in en_riesgo:
        print(fila_reporte(nombre, promedio))
    if len(en_riesgo) == 0:
        print("Nadie está en riesgo. ¡Todos aprueban!")
    print("-" * 50)
    print("En riesgo:", len(en_riesgo), "de", len(calificaciones), "alumnos con calificaciones")


# HU-09 Exportar el reporte a CSV
def opcion_exportar():
    if sin_calificaciones():
        return
    filas = filas_reporte(calificaciones)
    if exportar_csv(RUTA_REPORTE, ENCABEZADO_REPORTE, filas):
        print("\nReporte exportado a data/reporte_grupo.csv con", len(filas), "alumnos.")
        print("Ábrelo con doble clic: se abre en Excel.")
    else:
        print("\nNo se pudo exportar: cierra reporte_grupo.csv en Excel y vuelve a intentar.")


# HU-10 Estadísticas del grupo
def opcion_estadisticas():
    if sin_calificaciones():
        return
    datos = estadisticas(calificaciones)
    print("\nESTADÍSTICAS DEL GRUPO")
    print("-" * 50)
    print("Alumnos con calificaciones:", datos["total"])
    print("Aprobados:", datos["aprobados"], " Reprobados:", datos["reprobados"])
    print("Porcentaje de aprobación:", datos["porcentaje"], "%")
    print("Promedio grupal:", datos["promedio_grupal"])
    print("Promedio más alto:", datos["mas_alto"][0], "con", datos["mas_alto"][1])
    print("Promedio más bajo:", datos["mas_bajo"][0], "con", datos["mas_bajo"][1])
    print("-" * 50)


# HU-11 Corregir una calificación
def opcion_corregir():
    if sin_calificaciones():
        return
    texto = input("\nNombre del alumno: ")
    nombre = buscar_alumno(alumnos, texto)
    if nombre is None or nombre not in calificaciones:
        print("  No encontré calificaciones de", texto.strip(), "(revisa la opción 5).")
        return
    print("  Calificaciones actuales de", nombre + ":", calificaciones[nombre])
    parcial = input("  ¿Qué parcial corriges (1, 2 o 3)? ")
    nueva = input("  Nueva calificación (0 a 10): ")
    if corregir_calificacion(calificaciones, nombre, parcial, nueva):
        print("  Corregido:", calificaciones[nombre])
    else:
        print("  No se corrigió: el parcial va de 1 a 3 y la calificación de 0 a 10.")


# HU-12 Buscar a un alumno por matrícula
def pedir_matricula(nombre):
    texto = input("  Matrícula de " + nombre + " (Enter para omitir): ")
    if texto.strip() == "":
        print("  Sin matrícula. Puedes asignarla después (opción 12).")
    elif registrar_matricula(alumnos, matriculas, nombre, texto):
        print("  Matrícula guardada:", texto.strip())
    else:
        print("  Esa matrícula ya la tiene otro alumno. Asígnala después (opción 12).")


def opcion_buscar_matricula():
    if len(matriculas) == 0:
        print("\nAún no hay matrículas registradas (opciones 1 o 12).")
        return
    texto = input("\nMatrícula a buscar: ")
    nombre = buscar_por_matricula(matriculas, texto)
    if nombre is None:
        print("  No encontré la matrícula", texto.strip(), "en el grupo.")
        return
    mostrar_alumno(nombre)


def opcion_asignar_matricula():
    if len(alumnos) == 0:
        print("\nAún no hay alumnos registrados (opción 1).")
        return
    pendientes = alumnos_sin_matricula(alumnos, matriculas)
    print("\nASIGNAR MATRÍCULA")
    if len(pendientes) > 0:
        print("Alumnos sin matrícula:", ", ".join(lista_ordenada(pendientes)))
    texto = input("Nombre del alumno: ")
    nombre = buscar_alumno(alumnos, texto)
    if nombre is None:
        print("  No encontré a", texto.strip(), "en el grupo. Revisa la lista (opción 5).")
        return
    matricula = input("  Matrícula de " + nombre + ": ")
    if registrar_matricula(alumnos, matriculas, nombre, matricula):
        print("  Matrícula guardada:", matricula.strip())
    else:
        print("  No se guardó: la matrícula está vacía o ya la tiene otro alumno.")


# HU-13 Registrar por grupo y especialidad
def opcion_ver_grupos():
    if len(alumnos) == 0:
        print("\nAún no hay alumnos registrados (opción 1).")
        return
    filtro = input("\nGrupo a ver (Enter para ver todos): ")
    bloques = alumnos_por_grupo(alumnos, grupos, especialidades, filtro)
    if len(bloques) == 0:
        print("  No encontré alumnos en el grupo", normalizar_grupo(filtro) + ".")
        return
    print("\nALUMNOS POR GRUPO")
    for grupo, especialidad, nombres in bloques:
        print("-" * 50)
        print(grupo, "-", especialidad, "(" + str(len(nombres)), "alumnos)")
        numero = 1
        for nombre in nombres:
            print(linea_lista(numero, nombre))
            numero = numero + 1
    print("-" * 50)


def opcion_asignar_grupo():
    if len(alumnos) == 0:
        print("\nAún no hay alumnos registrados (opción 1).")
        return
    texto = input("\nNombre del alumno: ")
    nombre = buscar_alumno(alumnos, texto)
    if nombre is None:
        print("  No encontré a", texto.strip(), "en el grupo. Revisa la lista (opción 5).")
        return
    if nombre in grupos:
        print("  Actualmente está en", grupos[nombre], "-", especialidades[nombre])
    grupo = input("  Nuevo grupo (ej. 3AM): ")
    especialidad = input("  Especialidad (ej. Programación): ")
    if registrar_grupo(alumnos, grupos, especialidades, nombre, grupo, especialidad):
        print("  Listo:", nombre, "ahora está en", grupos[nombre], "-", especialidades[nombre])
    else:
        print("  No se guardó: faltó el grupo o la especialidad, o el grupo ya tiene",
              LIMITE_ALUMNOS, "alumnos.")


# HU-07 Guardar y cargar los datos
def guardar():
    if MODO_EJEMPLO:
        print("  (Modo ejemplo: no se guarda nada, tus datos reales están a salvo)")
        return
    guardar_datos(RUTA_DATOS, alumnos, calificaciones, matriculas, grupos, especialidades)
    print("  (Datos guardados en data/califiapp.json)")


def iniciar_datos():
    if MODO_EJEMPLO:
        ruta, nombre_archivo = RUTA_EJEMPLO, "data/ejemplo_grupo.json"
        print("*** MODO EJEMPLO: datos de práctica, no se guarda nada ***")
    else:
        ruta, nombre_archivo = RUTA_DATOS, "data/califiapp.json"
    datos = cargar_datos(ruta)
    if datos is None:
        print("¡Cuidado!", nombre_archivo, "está dañado. CalifiApp inicia vacía.")
        return
    alumnos.extend(datos["alumnos"])
    calificaciones.update(datos["calificaciones"])
    matriculas.update(datos.get("matriculas", {}))
    grupos.update(datos.get("grupos", {}))
    especialidades.update(datos.get("especialidades", {}))
    print("Se cargaron", len(alumnos), "alumnos de", nombre_archivo)


# ==============================================================
#  Menú principal
# ==============================================================
def main():
    iniciar_datos()
    opcion = ""
    while opcion != "0":
        print()
        print("=" * 50)
        print("  " + NOMBRE_APP + " - " + OBJETIVO)
        print("=" * 50)
        print("  1. Registrar alumnos             (HU-01)")
        print("  2. Capturar calificaciones       (HU-02)")
        print("  3. Calcular promedio y estatus   (HU-03)")
        print("  4. Mostrar reporte del grupo     (HU-04)")
        print("  5. Ver lista del grupo           (HU-05)")
        print("  6. Consultar a un alumno         (HU-06)")
        print("  7. Ver alumnos en riesgo         (HU-08)")
        print("  8. Exportar reporte a Excel      (HU-09)")
        print("  9. Estadísticas del grupo        (HU-10)")
        print("  10. Corregir una calificación    (HU-11)")
        print("  11. Buscar alumno por matrícula  (HU-12)")
        print("  12. Asignar matrícula a alumno   (HU-12)")
        print("  13. Ver alumnos por grupo        (HU-13)")
        print("  14. Asignar grupo y especialidad (HU-13)")
        print("  0. Salir")
        print("-" * 50)

        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            opcion_registrar()
            guardar()
        elif opcion == "2":
            opcion_capturar()
            guardar()
        elif opcion == "3":
            opcion_promedios()
        elif opcion == "4":
            opcion_reporte()
        elif opcion == "5":
            opcion_lista()
        elif opcion == "6":
            opcion_consultar()
        elif opcion == "7":
            opcion_riesgo()
        elif opcion == "8":
            opcion_exportar()
        elif opcion == "9":
            opcion_estadisticas()
        elif opcion == "10":
            opcion_corregir()
            guardar()
        elif opcion == "11":
            opcion_buscar_matricula()
        elif opcion == "12":
            opcion_asignar_matricula()
            guardar()
        elif opcion == "13":
            opcion_ver_grupos()
        elif opcion == "14":
            opcion_asignar_grupo()
            guardar()
        elif opcion == "0":
            print("Gracias por usar " + NOMBRE_APP + ". ¡Hasta pronto!")
        else:
            print("\nOpción no válida. Escribe un número del 0 al 14.")

        if opcion != "0":
            input("\nPresiona ENTER para volver al menú...")


if __name__ == "__main__":
    main()
