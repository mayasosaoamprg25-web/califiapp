# ==============================================================
#  Proyecto Scrum: "CalifiApp" - Control de calificaciones
#  Submódulo 2: Aplica metodologías ágiles para el desarrollo de software
#  CBTIS 200 - 3AM PGR
#
#  Versión del Sprint 3 (Práctica guiada 10): HU-01 a HU-15.
#  La lógica vive en calificaciones.py, el disco solo lo toca
#  almacen.py; aquí solo está el menú.
#  Ejecútalo desde la carpeta califiapp con:  python src/main.py
#  Modo de práctica (no guarda):  python src/main.py --ejemplo
#
#  Las calificaciones se capturan y consultan por GRUPO y después
#  por MATERIA (HU-14). Para abrir CalifiApp hay que escribir la
#  contraseña (HU-15).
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
#    pedir_grupo_materia() y opcion_ver_materias()          -> HU-14
#    iniciar_sesion() y crear_contrasena()                  -> HU-15
#  El menú principal, main(), llama a cada una según la opción.
# ==============================================================

from getpass import getpass
import sys

from calificaciones import (LIMITE_ALUMNOS, registrar_alumno, nombre_repetido, validar_calificacion,
                            calcular_promedio, obtener_estatus, fila_reporte,
                            promedio_grupal, lista_ordenada, linea_lista,
                            buscar_alumno, alumnos_sin_calificar,
                            alumnos_en_riesgo, ENCABEZADO_REPORTE, filas_reporte,
                            estadisticas, corregir_calificacion,
                            buscar_por_matricula, registrar_matricula, alumnos_sin_matricula,
                            LIMITE_TOTAL, normalizar_grupo, normalizar_especialidad,
                            contar_grupo, grupo_lleno, registrar_grupo, alumnos_por_grupo,
                            normalizar_materia, buscar_materia, inscribir_en_materia,
                            materias_registradas, alumnos_de_materia, materias_de_alumno,
                            grupos_registrados, alumnos_de_grupo_materia, materias_del_grupo,
                            calificaciones_de, migrar_calificaciones,
                            crear_clave, clave_correcta, clave_valida, LARGO_MINIMO_CLAVE)
from almacen import RUTA_DATOS, RUTA_EJEMPLO, guardar_datos, cargar_datos
from almacen import exportar_csv, ruta_reporte, nombre_reporte

NOMBRE_APP = "CalifiApp"
OBJETIVO = "Registrar y consultar las calificaciones de un grupo desde la consola"
PARCIALES = 3
INTENTOS_CLAVE = 3

alumnos = []          # HU-01: nombres de los alumnos
calificaciones = {}   # HU-02/14: materia -> {nombre -> [parcial 1, parcial 2, parcial 3]}
matriculas = {}       # HU-12: nombre -> matrícula
grupos = {}           # HU-13: nombre -> grupo (ej. 3AM)
especialidades = {}   # HU-13: nombre -> especialidad (ej. Programación)
materias = {}         # HU-14: materia -> lista de alumnos inscritos
clave = {}            # HU-15: sal y hash de la contraseña (nunca el texto)

# Modo ejemplo: python src/main.py --ejemplo (carga datos de práctica y NO guarda)
MODO_EJEMPLO = "--ejemplo" in sys.argv
datos_danados = False
archivo_cargado = ""


# HU-01 Registrar alumnos (HU-13: grupo y especialidad; HU-14: materia)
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
        materia = normalizar_materia(input("  Materia (ej. Matemáticas): "))
        if grupo == "" or especialidad == "" or materia == "":
            print("  No registrado: el grupo, la especialidad y la materia son obligatorios.")
        elif grupo_lleno(grupos, grupo):
            print("  No registrado: el grupo", grupo, "ya tiene", LIMITE_ALUMNOS, "alumnos.")
        elif registrar_alumno(alumnos, nombre, LIMITE_TOTAL):
            nombre = nombre.strip()
            registrar_grupo(alumnos, grupos, especialidades, nombre, grupo, especialidad)
            inscribir_en_materia(alumnos, materias, nombre, materia)
            print("  Registrado en", grupo, "-", especialidad + ", materia",
                  buscar_materia(materias, materia) + ".",
                  "Alumnos del grupo:", contar_grupo(grupos, grupo), "de", LIMITE_ALUMNOS)
            pedir_matricula(nombre)


# HU-14 Elegir primero el grupo y después la materia.
# Regresa (grupo, materia, nombres de esos alumnos) o None si no se pudo elegir.
def pedir_grupo_materia():
    if len(alumnos) == 0:
        print("\nPrimero registra alumnos (opción 1).")
        return None
    disponibles = grupos_registrados(grupos)
    if len(disponibles) == 0:
        print("\nNingún alumno tiene grupo todavía (opción 14).")
        return None
    print("\nGrupos:", ", ".join(disponibles))
    grupo = normalizar_grupo(input("Grupo: "))
    if grupo not in disponibles:
        print("  No encontré el grupo", grupo + ".")
        return None
    opciones = materias_del_grupo(grupos, materias, grupo)
    if len(opciones) == 0:
        print("  El grupo", grupo, "aún no tiene alumnos con materia (opciones 1 o 14).")
        return None
    print("Materias de", grupo + ":", ", ".join(opciones))
    materia = buscar_materia(materias, input("Materia: "))
    if materia is None or materia not in opciones:
        print("  No encontré esa materia en el grupo", grupo + ".")
        return None
    return grupo, materia, alumnos_de_grupo_materia(grupos, materias, grupo, materia)


# Refactorización: un solo lugar elige grupo y materia y revisa que ya haya
# calificaciones. Regresa (grupo, materia, nombres, calificaciones de esos
# alumnos) o None. La usan las opciones 3, 4, 7, 8, 9 y 10.
def elegir_con_calificaciones():
    seleccion = pedir_grupo_materia()
    if seleccion is None:
        return None
    grupo, materia, nombres = seleccion
    datos = calificaciones_de(calificaciones, nombres, materia)
    if len(datos) == 0:
        print("\nPrimero captura calificaciones de", grupo, "-", materia, "(opción 2).")
        return None
    return grupo, materia, nombres, datos


# HU-02 Capturar calificaciones (por grupo y materia)
def opcion_capturar():
    seleccion = pedir_grupo_materia()
    if seleccion is None:
        return
    grupo, materia, nombres = seleccion
    pendientes = alumnos_sin_calificar(nombres, calificaciones.get(materia, {}))
    if len(pendientes) == 0:
        print("\nTodos los alumnos de", grupo, "-", materia, "ya tienen sus calificaciones.")
        return
    print("\nCAPTURAR CALIFICACIONES de", grupo, "-", materia, "(de 0 a 10)")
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
        if materia not in calificaciones:
            calificaciones[materia] = {}
        calificaciones[materia][nombre] = parciales


# Refactorización (PG7): un solo lugar calcula los promedios del grupo.
# Regresa una lista de parejas (nombre, promedio) de los alumnos
# que ya tienen calificaciones. La usan HU-03 y HU-04.
def promedios_del_grupo(nombres, datos):
    resultado = []
    for nombre in nombres:
        if nombre in datos:
            promedio = calcular_promedio(datos[nombre])
            resultado.append((nombre, promedio))
    return resultado


# HU-03 Calcular promedio y estatus
def opcion_promedios():
    seleccion = elegir_con_calificaciones()
    if seleccion is None:
        return
    grupo, materia, nombres, datos = seleccion
    print("\nPROMEDIO Y ESTATUS de", grupo, "-", materia)
    for nombre, promedio in promedios_del_grupo(nombres, datos):
        print(" ", nombre, "->", promedio, obtener_estatus(promedio))


# HU-04 Mostrar reporte del grupo
def opcion_reporte():
    seleccion = elegir_con_calificaciones()
    if seleccion is None:
        return
    grupo, materia, nombres, datos = seleccion
    print("\nREPORTE DE", grupo, "-", materia)
    print("-" * 50)
    print("Alumno | Promedio | Estatus")
    print("-" * 50)
    promedios = []
    for nombre, promedio in promedios_del_grupo(nombres, datos):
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
    inscritas = materias_de_alumno(materias, nombre)
    if len(inscritas) == 0:
        print("  Aún no tiene materias (opción 14).")
        return
    for materia in inscritas:
        print("  Materia:", materia)
        parciales = calificaciones.get(materia, {}).get(nombre)
        if parciales is None:
            print("    Aún no tiene calificaciones (opción 2).")
            continue
        numero = 1
        for calificacion in parciales:
            print("    Parcial " + str(numero) + ": " + str(calificacion))
            numero = numero + 1
        promedio = calcular_promedio(parciales)
        print("    Promedio:", promedio, obtener_estatus(promedio))


# HU-08 Ver alumnos en riesgo
def opcion_riesgo():
    seleccion = elegir_con_calificaciones()
    if seleccion is None:
        return
    grupo, materia, nombres, datos = seleccion
    print("\nALUMNOS EN RIESGO de", grupo, "-", materia, "(promedio menor a 6)")
    print("-" * 50)
    en_riesgo = alumnos_en_riesgo(datos)
    for nombre, promedio in en_riesgo:
        print(fila_reporte(nombre, promedio))
    if len(en_riesgo) == 0:
        print("Nadie está en riesgo. ¡Todos aprueban!")
    print("-" * 50)
    print("En riesgo:", len(en_riesgo), "de", len(datos), "alumnos con calificaciones")


# HU-09 Exportar el reporte a CSV (el grupo y la materia que tú elijas)
def opcion_exportar():
    seleccion = elegir_con_calificaciones()
    if seleccion is None:
        return
    grupo, materia, nombres, datos = seleccion
    filas = filas_reporte(datos)
    archivo = nombre_reporte(grupo, materia)
    if exportar_csv(ruta_reporte(grupo, materia), ENCABEZADO_REPORTE, filas):
        print("\nReporte de", grupo, "-", materia, "exportado a data/" + archivo,
              "con", len(filas), "alumnos.")
        print("Ábrelo con doble clic: se abre en Excel.")
    else:
        print("\nNo se pudo exportar: cierra", archivo, "en Excel y vuelve a intentar.")


# HU-10 Estadísticas del grupo
def opcion_estadisticas():
    seleccion = elegir_con_calificaciones()
    if seleccion is None:
        return
    grupo, materia, nombres, datos = seleccion
    resumen = estadisticas(datos)
    print("\nESTADÍSTICAS DE", grupo, "-", materia)
    print("-" * 50)
    print("Alumnos con calificaciones:", resumen["total"])
    print("Aprobados:", resumen["aprobados"], " Reprobados:", resumen["reprobados"])
    print("Porcentaje de aprobación:", resumen["porcentaje"], "%")
    print("Promedio grupal:", resumen["promedio_grupal"])
    print("Promedio más alto:", resumen["mas_alto"][0], "con", resumen["mas_alto"][1])
    print("Promedio más bajo:", resumen["mas_bajo"][0], "con", resumen["mas_bajo"][1])
    print("-" * 50)


# HU-11 Corregir una calificación
def opcion_corregir():
    seleccion = elegir_con_calificaciones()
    if seleccion is None:
        return
    grupo, materia, nombres, datos = seleccion
    texto = input("\nNombre del alumno: ")
    nombre = buscar_alumno(list(datos), texto)
    if nombre is None:
        print("  No encontré calificaciones de", texto.strip(), "en", grupo, "-", materia + ".")
        return
    print("  Calificaciones actuales de", nombre + ":", datos[nombre])
    parcial = input("  ¿Qué parcial corriges (1, 2 o 3)? ")
    nueva = input("  Nueva calificación (0 a 10): ")
    if corregir_calificacion(calificaciones[materia], nombre, parcial, nueva):
        print("  Corregido:", calificaciones[materia][nombre])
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


# HU-13 + HU-14: cambia el grupo y la especialidad y, si quieres, suma una materia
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
    inscritas = materias_de_alumno(materias, nombre)
    if len(inscritas) > 0:
        print("  Materias actuales:", ", ".join(inscritas))
    grupo = input("  Nuevo grupo (ej. 3AM): ")
    especialidad = input("  Especialidad (ej. Programación): ")
    materia = input("  Materia a agregar (Enter para no agregar ninguna): ")
    if registrar_grupo(alumnos, grupos, especialidades, nombre, grupo, especialidad):
        print("  Listo:", nombre, "ahora está en", grupos[nombre], "-", especialidades[nombre])
        if materia.strip() != "":
            if inscribir_en_materia(alumnos, materias, nombre, materia):
                print("  Materia agregada:", buscar_materia(materias, materia))
            else:
                print("  No se agregó la materia: el alumno ya estaba inscrito en ella.")
    else:
        print("  No se guardó: faltó el grupo o la especialidad, o el grupo ya tiene",
              LIMITE_ALUMNOS, "alumnos.")


# HU-14 Ver los alumnos de cada materia
def opcion_ver_materias():
    if len(materias) == 0:
        print("\nAún no hay materias con alumnos (opciones 1 o 14).")
        return
    filtro = input("\nMateria a ver (Enter para ver todas): ")
    if filtro.strip() == "":
        mostrar = materias_registradas(materias)
    else:
        existente = buscar_materia(materias, filtro)
        if existente is None:
            print("  No encontré la materia", filtro.strip() + ". Materias:",
                  ", ".join(materias_registradas(materias)))
            return
        mostrar = [existente]
    print("\nALUMNOS POR MATERIA")
    for materia in mostrar:
        nombres = alumnos_de_materia(materias, materia)
        print("-" * 50)
        print(materia, "(" + str(len(nombres)), "alumnos)")
        numero = 1
        for nombre in nombres:
            print(linea_lista(numero, nombre) + "  [" + grupos.get(nombre, "SIN GRUPO") + "]")
            numero = numero + 1
    print("-" * 50)


# HU-07 Guardar y cargar los datos
def guardar():
    if MODO_EJEMPLO:
        print("  (Modo ejemplo: no se guarda nada, tus datos reales están a salvo)")
        return
    guardar_datos(RUTA_DATOS, alumnos, calificaciones, matriculas, grupos,
                  especialidades, materias, clave)
    print("  (Datos guardados en data/califiapp.json)")


def iniciar_datos():
    global datos_danados, archivo_cargado
    if MODO_EJEMPLO:
        ruta, archivo_cargado = RUTA_EJEMPLO, "data/ejemplo_grupo.json"
        print("*** MODO EJEMPLO: datos de práctica, no se guarda nada ***")
    else:
        ruta, archivo_cargado = RUTA_DATOS, "data/califiapp.json"
    datos = cargar_datos(ruta)
    if datos is None:
        datos_danados = True
        print("¡Cuidado!", archivo_cargado, "está dañado. CalifiApp inicia vacía.")
        return
    alumnos.extend(datos["alumnos"])
    matriculas.update(datos.get("matriculas", {}))
    grupos.update(datos.get("grupos", {}))
    especialidades.update(datos.get("especialidades", {}))
    materias.update(datos.get("materias", {}))
    calificaciones.update(migrar_calificaciones(datos["calificaciones"], materias))
    if not MODO_EJEMPLO:
        clave.update(datos.get("clave", {}))


# HU-15 Contraseña para abrir CalifiApp
def crear_contrasena():
    print("\nPRIMERA VEZ: crea la contraseña de CalifiApp (mínimo", LARGO_MINIMO_CLAVE, "caracteres)")
    while True:
        primera = getpass("Nueva contraseña: ")
        if not clave_valida(primera):
            print("  Muy corta: escribe al menos", LARGO_MINIMO_CLAVE, "caracteres.")
        elif getpass("Repite la contraseña: ") != primera:
            print("  No coinciden. Intenta otra vez.")
        else:
            break
    clave.update(crear_clave(primera))
    print("Contraseña creada. No la olvides.")
    # Si el archivo de datos estaba dañado, no se guarda todavía para no perderlo
    if not datos_danados:
        guardar()
    return True


def iniciar_sesion():
    if MODO_EJEMPLO:
        return True
    if len(clave) == 0:
        return crear_contrasena()
    intento = 1
    while intento <= INTENTOS_CLAVE:
        if clave_correcta(clave, getpass("Contraseña: ")):
            return True
        print("  Contraseña incorrecta. Intento", intento, "de", INTENTOS_CLAVE)
        intento = intento + 1
    print("Demasiados intentos. CalifiApp se cerrará.")
    return False


# ==============================================================
#  Menú principal
# ==============================================================
def main():
    iniciar_datos()
    if not iniciar_sesion():
        return
    if not datos_danados:
        print("Se cargaron", len(alumnos), "alumnos de", archivo_cargado)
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
        print("  14. Asignar grupo, especialidad y materia (HU-13)")
        print("  15. Ver alumnos por materia      (HU-14)")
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
        elif opcion == "15":
            opcion_ver_materias()
        elif opcion == "0":
            print("Gracias por usar " + NOMBRE_APP + ". ¡Hasta pronto!")
        else:
            print("\nOpción no válida. Escribe un número del 0 al 15.")

        if opcion != "0":
            input("\nPresiona ENTER para volver al menú...")


if __name__ == "__main__":
    main()
