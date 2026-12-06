import hashlib
import hmac
import secrets

LIMITE_ALUMNOS = 30   # máximo de alumnos POR GRUPO
LIMITE_TOTAL = 999    # tope de toda la aplicación (varios grupos)
MINIMA_APROBATORIA = 6

# calificaciones.py - Lógica de CalifiApp (una función por criterio)
# Cada función responde a un criterio de aceptación de las HU-01 a HU-04.


# HU-01 Registrar alumnos
def nombre_repetido(alumnos, nombre):
    return buscar_alumno(alumnos, nombre) is not None


def registrar_alumno(alumnos, nombre, limite=LIMITE_ALUMNOS):
    nombre = nombre.strip()
    if nombre == "" or len(alumnos) >= limite:
        return False
    if nombre_repetido(alumnos, nombre):
        return False
    alumnos.append(nombre)
    return True


# HU-02 Capturar calificaciones
def validar_calificacion(texto):
    try:
        calificacion = float(texto)
    except ValueError:
        return None
    if calificacion < 0 or calificacion > 10:
        return None
    return calificacion


# HU-03 Calcular promedio y estatus
def calcular_promedio(calificaciones):
    return round(sum(calificaciones) / len(calificaciones), 1)


def obtener_estatus(promedio):
    if promedio >= MINIMA_APROBATORIA:
        return "APROBADO"
    return "REPROBADO"


# HU-04 Mostrar reporte del grupo
def fila_reporte(nombre, promedio):
    return nombre + " | " + str(promedio) + " | " + obtener_estatus(promedio)


def promedio_grupal(promedios):
    if len(promedios) == 0:
        return 0.0
    return round(sum(promedios) / len(promedios), 1)


# HU-05 Ver la lista del grupo
def lista_ordenada(alumnos):
    return sorted(alumnos, key=str.lower)


def linea_lista(numero, nombre):
    return str(numero) + ". " + nombre


# HU-06 Consultar a un alumno
def buscar_alumno(alumnos, nombre):
    nombre = nombre.strip().lower()
    for registrado in alumnos:
        if registrado.lower() == nombre:
            return registrado
    return None


# HU-02 (defecto del Sprint 2): capturar solo a los que faltan
def alumnos_sin_calificar(alumnos, calificaciones):
    pendientes = []
    for nombre in alumnos:
        if nombre not in calificaciones:
            pendientes.append(nombre)
    return pendientes


# HU-08 Ver alumnos en riesgo
def promedio_de(pareja):
    return pareja[1]


def alumnos_en_riesgo(calificaciones):
    en_riesgo = []
    for nombre in calificaciones:
        promedio = calcular_promedio(calificaciones[nombre])
        if promedio < MINIMA_APROBATORIA:
            en_riesgo.append((nombre, promedio))
    return sorted(en_riesgo, key=promedio_de)


# HU-09 Exportar el reporte a CSV
ENCABEZADO_REPORTE = ["Alumno", "Parcial 1", "Parcial 2", "Parcial 3", "Promedio", "Estatus"]


def promedio_de_fila(fila):
    return fila[4]


def filas_reporte(calificaciones):
    filas = []
    for nombre in calificaciones:
        parciales = calificaciones[nombre]
        promedio = calcular_promedio(parciales)
        fila = [nombre] + parciales + [promedio, obtener_estatus(promedio)]
        filas.append(fila)
    return sorted(filas, key=promedio_de_fila)


# HU-10 Estadísticas del grupo
def porcentaje_aprobacion(aprobados, total):
    if total == 0:
        return 0.0
    return round(aprobados * 100 / total, 1)


def estadisticas(calificaciones):
    filas = filas_reporte(calificaciones)
    promedios = []
    aprobados = 0
    for fila in filas:
        promedios.append(fila[4])
        if fila[5] == "APROBADO":
            aprobados = aprobados + 1
    return {
        "total": len(filas),
        "aprobados": aprobados,
        "reprobados": len(filas) - aprobados,
        "porcentaje": porcentaje_aprobacion(aprobados, len(filas)),
        "promedio_grupal": promedio_grupal(promedios),
        "mas_bajo": [filas[0][0], filas[0][4]],
        "mas_alto": [filas[-1][0], filas[-1][4]],
    }


# HU-11 Corregir una calificación
def corregir_calificacion(calificaciones, nombre, texto_parcial, texto_calificacion):
    if texto_parcial not in ["1", "2", "3"]:
        return False
    calificacion = validar_calificacion(texto_calificacion)
    if calificacion is None:
        return False
    posicion = int(texto_parcial) - 1
    calificaciones[nombre][posicion] = calificacion
    return True


# HU-12 Buscar a un alumno por matrícula
# matriculas es un diccionario: nombre -> matrícula
def buscar_por_matricula(matriculas, texto):
    texto = texto.strip().lower()
    if texto == "":
        return None
    for nombre in matriculas:
        if matriculas[nombre].lower() == texto:
            return nombre
    return None


def registrar_matricula(alumnos, matriculas, nombre, matricula):
    matricula = matricula.strip()
    if matricula == "" or nombre not in alumnos:
        return False
    dueno = buscar_por_matricula(matriculas, matricula)
    if dueno is not None and dueno != nombre:
        return False
    matriculas[nombre] = matricula
    return True


def alumnos_sin_matricula(alumnos, matriculas):
    sin_matricula = []
    for nombre in alumnos:
        if nombre not in matriculas:
            sin_matricula.append(nombre)
    return sin_matricula


# HU-13 Registrar por grupo y especialidad
# grupos y especialidades son diccionarios: nombre -> texto
def normalizar_grupo(texto):
    return texto.strip().upper()


def normalizar_especialidad(texto):
    texto = texto.strip()
    if texto == "":
        return ""
    return texto[0].upper() + texto[1:]


def contar_grupo(grupos, grupo):
    grupo = normalizar_grupo(grupo)
    contador = 0
    for nombre in grupos:
        if grupos[nombre] == grupo:
            contador = contador + 1
    return contador


def grupo_lleno(grupos, grupo, limite=LIMITE_ALUMNOS):
    return contar_grupo(grupos, grupo) >= limite


def registrar_grupo(alumnos, grupos, especialidades, nombre, grupo, especialidad):
    grupo = normalizar_grupo(grupo)
    especialidad = normalizar_especialidad(especialidad)
    if grupo == "" or especialidad == "" or nombre not in alumnos:
        return False
    # Cambiar solo la especialidad dentro del mismo grupo siempre se permite
    if grupos.get(nombre) != grupo and grupo_lleno(grupos, grupo):
        return False
    grupos[nombre] = grupo
    especialidades[nombre] = especialidad
    return True


def alumnos_por_grupo(alumnos, grupos, especialidades, filtro=""):
    filtro = normalizar_grupo(filtro)
    bloques = {}
    for nombre in alumnos:
        grupo = grupos.get(nombre, "SIN GRUPO")
        especialidad = especialidades.get(nombre, "Sin especialidad")
        if filtro != "" and grupo != filtro:
            continue
        clave = (grupo, especialidad)
        if clave not in bloques:
            bloques[clave] = []
        bloques[clave].append(nombre)
    resultado = []
    for clave in sorted(bloques):
        resultado.append((clave[0], clave[1], lista_ordenada(bloques[clave])))
    return resultado


# HU-14 Registrar alumnos por materia
# materias es un diccionario: materia -> lista de nombres de alumnos
def normalizar_materia(texto):
    texto = texto.strip()
    if texto == "":
        return ""
    return texto[0].upper() + texto[1:]


def buscar_materia(materias, texto):
    texto = texto.strip().lower()
    for registrada in materias:
        if registrada.lower() == texto:
            return registrada
    return None


def inscribir_en_materia(alumnos, materias, nombre, materia):
    materia = normalizar_materia(materia)
    if materia == "" or nombre not in alumnos:
        return False
    existente = buscar_materia(materias, materia)
    if existente is not None:
        materia = existente
    if nombre in materias.get(materia, []):
        return False
    if materia not in materias:
        materias[materia] = []
    materias[materia].append(nombre)
    return True


def materias_registradas(materias):
    return sorted(materias, key=str.lower)


def alumnos_de_materia(materias, materia):
    existente = buscar_materia(materias, materia)
    if existente is None:
        return []
    return lista_ordenada(materias[existente])


def materias_de_alumno(materias, nombre):
    resultado = []
    for materia in materias:
        if nombre in materias[materia]:
            resultado.append(materia)
    return sorted(resultado, key=str.lower)


# HU-14 (continuación): calificaciones por grupo y materia
# calificaciones ahora es: materia -> {nombre -> [parcial 1, parcial 2, parcial 3]}
def grupos_registrados(grupos):
    return sorted(set(grupos.values()))


def alumnos_de_grupo_materia(grupos, materias, grupo, materia):
    grupo = normalizar_grupo(grupo)
    existente = buscar_materia(materias, materia)
    if existente is None:
        return []
    resultado = []
    for nombre in materias[existente]:
        if grupos.get(nombre) == grupo:
            resultado.append(nombre)
    return lista_ordenada(resultado)


def materias_del_grupo(grupos, materias, grupo):
    resultado = []
    for materia in materias:
        if len(alumnos_de_grupo_materia(grupos, materias, grupo, materia)) > 0:
            resultado.append(materia)
    return sorted(resultado, key=str.lower)


def calificaciones_de(calificaciones, nombres, materia):
    # Diccionario nombre -> parciales, solo de los alumnos indicados en esa materia
    de_materia = calificaciones.get(materia, {})
    resultado = {}
    for nombre in nombres:
        if nombre in de_materia:
            resultado[nombre] = de_materia[nombre]
    return resultado


def migrar_calificaciones(calificaciones, materias):
    # Los archivos anteriores guardaban nombre -> [parciales] sin materia.
    # Se pasan a la materia única del alumno o, si no hay una sola, a "General".
    nuevas = {}
    for clave in calificaciones:
        valor = calificaciones[clave]
        if isinstance(valor, dict):
            nuevas[clave] = valor
            continue
        inscritas = materias_de_alumno(materias, clave)
        materia = inscritas[0] if len(inscritas) == 1 else "General"
        if materia == "General":
            if "General" not in materias:
                materias["General"] = []
            if clave not in materias["General"]:
                materias["General"].append(clave)
        if materia not in nuevas:
            nuevas[materia] = {}
        nuevas[materia][clave] = valor
    return nuevas


# HU-15 Contraseña para abrir CalifiApp (se guarda sal + hash, nunca el texto)
LARGO_MINIMO_CLAVE = 4


def clave_valida(texto):
    return len(texto) >= LARGO_MINIMO_CLAVE


def hash_clave(texto, sal):
    return hashlib.pbkdf2_hmac("sha256", texto.encode("utf-8"), bytes.fromhex(sal), 100000).hex()


def crear_clave(texto):
    sal = secrets.token_hex(16)
    return {"sal": sal, "hash": hash_clave(texto, sal)}


def clave_correcta(clave, texto):
    if "sal" not in clave or "hash" not in clave:
        return False
    return hmac.compare_digest(hash_clave(texto, clave["sal"]), clave["hash"])
