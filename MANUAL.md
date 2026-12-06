# Manual de usuario de CalifiApp

Para el docente que usa CalifiApp. No necesitas saber programar.

## 1. Abrir CalifiApp

1. Abre la carpeta **califiapp** en el Explorador de archivos.
2. Haz clic en la barra de direcciones, escribe `powershell` y presiona Enter.
3. Escribe `python src/main.py` y presiona Enter.
4. **Contraseña.** La primera vez, CalifiApp te pide crear una contraseña (mínimo 4 caracteres) y escribirla dos veces. Al escribirla no se ve nada en pantalla: es normal. Las siguientes veces solo la escribes; tienes 3 intentos. Después aparece el menú con las opciones.

> ¿Solo quieres conocer el programa? Usa `python src/main.py --ejemplo`: carga 8 alumnos de práctica (grupos 3AM y 3BM, materias Matemáticas y Programación), no pide contraseña y no guarda nada.

## 2. Las opciones, una por una

Escribe el número de la opción y presiona Enter. Al terminar, presiona Enter para volver al menú.

**Primero el grupo y después la materia.** Las opciones 2, 3, 4, 7, 8, 9 y 10 te preguntan primero el **grupo** (ej. 3AM) y luego la **materia** (ej. Matemáticas). Te muestran las opciones disponibles y trabajan solo con los alumnos de ese grupo que están inscritos en esa materia. Las calificaciones se guardan por materia: un alumno puede tener calificaciones distintas en cada una.

| Opción | Qué hace | Cómo se usa |
|--------|----------|-------------|
| 1. Registrar alumnos | Da de alta a tus alumnos (máximo 30 por grupo, sin repetir nombres). | Escribe un nombre y Enter; luego el grupo (ej. 3AM), la especialidad (ej. Programación) y la materia (ej. Matemáticas), que son obligatorios; al final la matrícula (Enter para omitirla). Si el alumno cursa más materias, agrégalas después con la opción 14. Para terminar, deja el nombre vacío. |
| 2. Capturar calificaciones | Pide los 3 parciales del grupo y la materia que elijas, solo de los alumnos que aún no tienen. | Escribe el grupo, luego la materia, y después cada calificación de 0 a 10 (puedes usar 8.5). |
| 3. Calcular promedio y estatus | Muestra el promedio de cada alumno del grupo y la materia que elijas, y si está APROBADO (6 o más) o REPROBADO. | Escribe el grupo y la materia. |
| 4. Mostrar reporte del grupo | Muestra una tabla con los alumnos del grupo y la materia que elijas, el promedio grupal y el total. | Escribe el grupo y la materia. |
| 5. Ver lista del grupo | Muestra a los alumnos en orden alfabético y cuántos hay en total. | Solo elige la opción. |
| 6. Consultar a un alumno | Muestra su matrícula, grupo y, por cada materia en que está inscrito, sus 3 parciales y su promedio. | Escribe su nombre (no importan mayúsculas ni minúsculas). |
| 7. Ver alumnos en riesgo | Lista a los alumnos del grupo y la materia que elijas con promedio menor a 6, del más bajo al más alto. | Escribe el grupo y la materia. |
| 8. Exportar reporte a Excel | Crea el archivo de Excel del grupo y la materia que elijas, con sus alumnos del promedio más bajo al más alto. Cada grupo y materia tiene su propio archivo, por ejemplo `reporte_3AM_Matemáticas.csv`. | Escribe el grupo y la materia, y abre con doble clic el archivo que indica en la carpeta `data`: se abre en Excel. |
| 9. Estadísticas del grupo | Muestra, del grupo y la materia que elijas, cuántos aprueban y reprueban, el porcentaje de aprobación, el promedio grupal y quién tiene el promedio más alto y más bajo. | Escribe el grupo y la materia. |
| 10. Corregir una calificación | Cambia un solo parcial que capturaste mal, sin capturar todo otra vez. | Escribe el grupo y la materia, el nombre del alumno, el número de parcial (1, 2 o 3) y la nueva calificación (0 a 10). |
| 11. Buscar alumno por matrícula | Muestra al alumno con esa matrícula: su nombre, parciales y promedio. | Escribe la matrícula (no importan mayúsculas ni minúsculas). |
| 12. Asignar matrícula a alumno | Guarda o cambia la matrícula de un alumno ya registrado (no se puede repetir). | Escribe el nombre del alumno y su matrícula. |
| 13. Ver alumnos por grupo | Muestra a los alumnos separados por grupo y especialidad, con cuántos hay en cada uno. | Escribe un grupo (ej. 3AM) o deja vacío para ver todos. |
| 14. Asignar grupo, especialidad y materia | Cambia el grupo y la especialidad de un alumno y, si quieres, le agrega una materia. Es la forma de inscribirlo en más materias o de darle materia a los alumnos registrados antes (aparecen como SIN GRUPO). | Escribe el nombre, el grupo, la especialidad y la materia a agregar (Enter si no quieres agregar ninguna). |
| 15. Ver alumnos por materia | Muestra los alumnos de cada materia en orden alfabético, con su grupo y cuántos hay. | Escribe una materia o deja vacío para ver todas. |
| 0. Salir | Cierra CalifiApp. | Tus datos ya quedaron guardados. |

## 3. ¿Dónde quedan mis datos?

- Tus alumnos y calificaciones se guardan solos en la carpeta `data`, en el archivo `califiapp.json`. No lo borres.
- Cada reporte para Excel queda en la carpeta `data` con el nombre `reporte_<grupo>_<materia>.csv`; se vuelve a crear cada vez que usas la opción 8 con ese grupo y materia.
- En modo ejemplo (`--ejemplo`) no se guarda nada: tus datos reales están a salvo.
- Respalda la carpeta **califiapp** completa en una USB o en la nube al terminar de trabajar.

## 4. Si algo sale mal

| Mensaje | Qué hacer |
|---------|-----------|
| No se pudo exportar: cierra reporte_3AM_Matemáticas.csv en Excel y vuelve a intentar. (el nombre cambia según el grupo y la materia) | Ese reporte está abierto en Excel. Ciérralo y elige otra vez la opción 8. |
| ¡Cuidado! data/califiapp.json está dañado. CalifiApp inicia vacía. | El archivo de datos se dañó. No registres nada todavía: restaura tu último respaldo de la carpeta `data`. Si guardas ahora, se perderá el archivo dañado. |
| `python` no se reconoce como un comando | Escribe `py src/main.py` en lugar de `python src/main.py`. Si tampoco funciona, Python no está instalado. |
| Primero captura calificaciones de 3AM - Matemáticas (opción 2). | Ese grupo y materia aún no tienen calificaciones: usa la opción 2 antes de las opciones 3, 4, 7, 8, 9 o 10. |
| No encontré el grupo X. / No encontré esa materia en el grupo X. | Escribe el grupo o la materia como aparecen en la lista que muestra CalifiApp (no importan mayúsculas ni minúsculas). |
| El grupo X aún no tiene alumnos con materia. | Asigna materia a los alumnos con la opción 14. |
| Contraseña incorrecta. Intento 1 de 3 | Escríbela otra vez. Después de 3 intentos CalifiApp se cierra; ábrela de nuevo. |
| No se corrigió: el parcial va de 1 a 3 y la calificación de 0 a 10. | Revisa que escribiste 1, 2 o 3 como parcial y un número entre 0 y 10. |
| No encontré a (nombre) en el grupo (revisa la opción 5). | Al inscribir en una materia, el alumno debe estar registrado. Escribe su nombre como aparece en la lista. |
| No se inscribió: (nombre) ya está en (materia). | Ese alumno ya estaba inscrito en esa materia. No hace falta repetirlo. |
| No registrado: el grupo X ya tiene 30 alumnos. | Ese grupo está lleno. Registra al alumno en otro grupo. |
| Opción no válida. Escribe un número del 0 al 15. | Escribe solo el número de una opción del menú. |

## 5. Si olvidas la contraseña

1. Cierra CalifiApp y haz una copia de `data/califiapp.json` (por si acaso).
2. Abre `data/califiapp.json` con el Bloc de notas.
3. Busca el bloque que empieza con `"clave"` y déjalo como `"clave": {}` (borra lo que está entre las llaves).
4. Guarda el archivo. La próxima vez que abras CalifiApp te pedirá crear una contraseña nueva. Tus alumnos y calificaciones no se pierden.

> La contraseña protege la entrada al programa, no cifra el archivo de datos: cuida también la carpeta **califiapp** y tus respaldos.
