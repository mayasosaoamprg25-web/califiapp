# CalifiApp

Registrar y consultar las calificaciones de un grupo desde la consola.

Proyecto Scrum del **Submódulo 2: Aplica metodologías ágiles para el desarrollo de software**
CBTIS No. 200 · Programación · 3AM PGR · Docente: Mtro. Omar Torres Sánchez

## Equipo Scrum

| Rol | Integrante |
|-----|------------|
| Product Owner | Ana López Hernández |
| Scrum Master | Luis Pérez Ramírez |
| Equipo de desarrollo | Ana López, Luis Pérez |

## Historias de usuario terminadas

| HU | Historia | Estado |
|----|----------|--------|
| HU-01 | Registrar alumnos (máximo 30 por grupo, sin nombres repetidos) | Terminada |
| HU-02 | Capturar calificaciones de 0 a 10 | Terminada (Sprint 2: solo pide a los que faltan) |
| HU-03 | Calcular promedio y estatus (aprueba con 6) | Terminada |
| HU-04 | Mostrar reporte del grupo | Terminada |
| HU-05 | Ver la lista del grupo en orden alfabético con su total | Terminada (Sprint 1) |
| HU-06 | Consultar a un alumno: sus parciales y su promedio | Terminada (Sprint 1) |
| HU-07 | Guardar el grupo en data/califiapp.json y cargarlo al abrir | Terminada (Sprint 2) |
| HU-08 | Ver alumnos en riesgo (promedio menor a 6), del más bajo al más alto | Terminada (Sprint 2) |
| HU-09 | Exportar a un CSV que abre en Excel el reporte del grupo y la materia que elijas (de menor a mayor promedio) | Terminada (Sprint 3) |
| HU-10 | Estadísticas del grupo: aprobados, porcentaje, promedio grupal, más alto y más bajo | Terminada (Sprint 3) |
| HU-11 | Corregir una calificación sin capturar todo otra vez | Terminada (Sprint 3, historia de reserva) |
| HU-12 | Buscar a un alumno por matrícula (opciones 11 y 12; la matrícula es opcional) | Terminada |
| HU-13 | Registrar alumnos por grupo y especialidad; ver la lista por grupo (opciones 13 y 14) | Terminada |
| HU-14 | Registrar alumnos por materia (obligatoria al registrarlos) y capturar, consultar y exportar las calificaciones por grupo y después materia (opciones 2 a 4, 7 a 10, 14 y 15) | Terminada |
| HU-15 | Contraseña para abrir CalifiApp | Terminada |

## Sprints y velocidad

**Sprint 1 (9 y 10 de noviembre de 2026)** · Objetivo: que el docente pueda consultar a su grupo sin salir de la aplicación. Opciones 5 y 6, 18 pruebas. Velocidad: 6 puntos.

**Sprint 2 (17 y 20 de noviembre de 2026)** · Objetivo: que CalifiApp recuerde al grupo al cerrarla y avise qué alumnos van reprobando. Módulo `almacen.py`, opción 7 y corrección del defecto de captura. 26 pruebas. Velocidad: 7 puntos.

**Sprint 3 (24, 27 y 30 de noviembre y 1 de diciembre de 2026)** · Objetivo: que CalifiApp salga al mundo: reporte en Excel, estadísticas, corrección de calificaciones, datos de ejemplo y poder instalarse siguiendo solo este README. Opciones 8, 9 y 10, modo `--ejemplo`, refactorización, README y MANUAL. 38 pruebas. Velocidad: 8 puntos.

Velocidad promedio de los 3 sprints: (6 + 7 + 8) ÷ 3 = 7 puntos.

## Requisitos

- Windows 10 u 11 con **Python 3.10 o más reciente** (comprueba con `python --version`).
- No necesita internet ni librerías externas: solo usa la biblioteca estándar de Python (`json`, `csv`, `os`, `sys`, `getpass`, `hashlib`, `hmac`, `secrets`, `unittest`).
- Excel (o cualquier hoja de cálculo) para abrir el reporte exportado.

## Instalación paso a paso (en una computadora nueva)

1. Copia la carpeta **califiapp** a **Documentos** (o extrae el ZIP ahí).
2. Abre PowerShell **dentro de la carpeta califiapp**.
3. Crea el entorno virtual (solo la primera vez):

   ```
   python -m venv .venv
   ```

4. Actívalo. Si PowerShell dice que "la ejecución de scripts está deshabilitada", escribe primero la segunda línea:

   ```
   .venv\Scripts\Activate.ps1
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   ```

   Al activarlo, la línea empieza con **(.venv)**.

5. Instala los requisitos (no descarga nada, pero deja el ritual listo para el futuro):

   ```
   pip install -r requirements.txt
   ```

## Cómo ejecutar

```
python src/main.py
```

Modo de práctica, con 8 alumnos de ejemplo y **sin guardar nada** (tus datos reales no se tocan):

```
python src/main.py --ejemplo
```

Si `python` no se reconoce, usa `py` en lugar de `python`.

La **primera vez** CalifiApp te pide crear una contraseña (mínimo 4 caracteres, la escribes dos veces). Después la pide cada vez que abres el programa, con 3 intentos. En modo `--ejemplo` no pide contraseña. La contraseña no se guarda como texto sino como una huella (sal + hash) dentro de `data/califiapp.json`. Ojo: protege la **entrada al programa**, no cifra el archivo de datos.

**¿Olvidaste la contraseña?** Cierra CalifiApp, haz una copia de `data/califiapp.json`, ábrelo con el Bloc de notas y borra el contenido de `"clave"` dejando `"clave": {}`. La próxima vez que abras CalifiApp te pedirá crear una contraseña nueva.

Los datos se guardan solos en `data/califiapp.json` cada vez que registras alumnos, capturas o corriges calificaciones. Cada reporte para Excel queda en `data/reporte_<grupo>_<materia>.csv` (por ejemplo `data/reporte_3AM_Matemáticas.csv`).

## Ejemplos de uso

```
PS ...\califiapp> python src/main.py --ejemplo
*** MODO EJEMPLO: datos de práctica, no se guarda nada ***
Se cargaron 8 alumnos de data/ejemplo_grupo.json
Elige una opción: 9

Grupos: 3AM, 3BM
Grupo: 3AM
Materias de 3AM: Matemáticas, Programación
Materia: Matemáticas

ESTADÍSTICAS DE 3AM - Matemáticas
Alumnos con calificaciones: 4
Aprobados: 3  Reprobados: 1
Porcentaje de aprobación: 75.0 %
Promedio grupal: 7.2
Promedio más alto: Carla Ruiz con 9.5
Promedio más bajo: Beto Díaz con 4.0
```

Opción 8: eliges el **grupo** y después la **materia**, y crea el archivo de ese grupo y materia, por ejemplo `data/reporte_3AM_Matemáticas.csv` (se abre con doble clic en Excel, del promedio más bajo al más alto). Cada grupo y materia tiene su propio archivo. Si el archivo está abierto en Excel, CalifiApp avisa que lo cierres y vuelvas a intentar.

Opción 10: eliges grupo y materia, y corrige un solo parcial de un alumno (por ejemplo, el parcial 3 de Ana López con 8) y guarda el cambio.

Opción 11: escribes una matrícula (sin importar mayúsculas) y CalifiApp muestra al alumno con sus parciales y promedio. Opción 12: asigna o cambia la matrícula de un alumno ya registrado. Las matrículas se guardan en `data/califiapp.json` y no se pueden repetir.

Opción 1: ahora pide **grupo** (ej. 3AM) y **especialidad** (ej. Programación) de cada alumno; son obligatorios y cada grupo admite máximo 30 alumnos. Opción 13: muestra los alumnos separados por grupo y especialidad (o solo un grupo). Opción 14: cambia el grupo y la especialidad de un alumno ya registrado y, si quieres, le **agrega una materia** (es la forma de inscribirlo en más materias o de darle materia a los alumnos registrados antes); los alumnos anteriores aparecen como SIN GRUPO hasta que les asignes grupo.

**Calificaciones por grupo y materia (HU-14).** Las calificaciones se guardan por materia: un mismo alumno puede tener calificaciones distintas en cada materia que cursa. Al registrar un alumno (opción 1) la **materia** es obligatoria, igual que el grupo y la especialidad. Las opciones 2, 3, 4, 7, 8, 9 y 10 preguntan primero el **grupo** y después la **materia**, y trabajan solo con los alumnos de ese grupo inscritos en esa materia. Un alumno puede estar en varias materias (se agregan con la opción 14), pero no dos veces en la misma. Opción 15: muestra los alumnos de una materia (o de todas) en orden alfabético, con su grupo y su total. La opción 6 muestra, por cada materia del alumno, sus parciales y su promedio.

Si abres un archivo guardado antes de HU-14 (calificaciones sin materia), CalifiApp las pasa solas a la única materia del alumno o, si no tiene una sola, a una materia llamada **General** donde queda inscrito.

## Cómo correr las pruebas

```
python -m unittest discover -s tests -v
```

Debe decir **Ran 83 tests** y **OK**.

## Estructura del proyecto

```
califiapp/
├── README.md               <- la "portada" del proyecto (para quien instala)
├── MANUAL.md               <- manual de usuario (para el docente)
├── requirements.txt        (sin librerías externas)
├── data/
│   ├── califiapp.json      (lo crea CalifiApp: alumnos y calificaciones reales)
│   ├── ejemplo_grupo.json  (8 alumnos de práctica para --ejemplo)
│   ├── reporte_3AM_Matemáticas.csv  (un archivo por grupo y materia, lo crea la opción 8)
│   └── LEEME.txt
├── src/
│   ├── main.py             (menú de consola)
│   ├── calificaciones.py   (lógica de las HU)
│   └── almacen.py          (el ÚNICO que toca el disco: JSON y CSV)
└── tests/
    ├── test_calificaciones.py  (64 pruebas)
    └── test_almacen.py         (19 pruebas)
```

## Definición de Terminado (DoD)

Una tarjeta pasa a **Terminado** solo si cumple las 5:

- [ ] Cumple los criterios de aceptación de su historia.
- [ ] Las pruebas pasan: `python -m unittest discover -s tests` dice **OK**.
- [ ] Un compañero del equipo revisó el cambio en la pantalla.
- [ ] El README quedó actualizado.
- [ ] El MANUAL quedó actualizado.

## Reglas del equipo

- Antes de mover una tarjeta a Terminado corre las pruebas: deben decir **OK**.
- Primero la prueba (rojo), luego el código (verde).
- Solo `almacen.py` abre archivos; `calificaciones.py` y `main.py` no tocan el disco.
- Al final de cada clase respalda la carpeta **califiapp** completa (USB, Drive o Classroom): la PC del laboratorio se congela.
