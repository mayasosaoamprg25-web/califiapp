# Manual de usuario de CalifiApp

Para el docente que usa CalifiApp. No necesitas saber programar.

## 1. Abrir CalifiApp

1. Abre la carpeta **califiapp** en el Explorador de archivos.
2. Haz clic en la barra de direcciones, escribe `powershell` y presiona Enter.
3. Escribe `python src/main.py` y presiona Enter. Aparece el menú con las opciones.

> ¿Solo quieres conocer el programa? Usa `python src/main.py --ejemplo`: carga 8 alumnos de práctica y no guarda nada.

## 2. Las opciones, una por una

Escribe el número de la opción y presiona Enter. Al terminar, presiona Enter para volver al menú.

| Opción | Qué hace | Cómo se usa |
|--------|----------|-------------|
| 1. Registrar alumnos | Da de alta a tus alumnos (máximo 30 por grupo, sin repetir nombres). | Escribe un nombre y Enter; luego el grupo (ej. 3AM) y la especialidad (ej. Programación), que son obligatorios; al final la matrícula (Enter para omitirla). Para terminar, deja el nombre vacío. |
| 2. Capturar calificaciones | Pide los 3 parciales solo de los que aún no tienen. | Escribe cada calificación de 0 a 10 (puedes usar 8.5). |
| 3. Calcular promedio y estatus | Muestra el promedio de cada alumno y si está APROBADO (6 o más) o REPROBADO. | Solo elige la opción. |
| 4. Mostrar reporte del grupo | Muestra una tabla con todos los alumnos, el promedio grupal y el total. | Solo elige la opción. |
| 5. Ver lista del grupo | Muestra a los alumnos en orden alfabético y cuántos hay en total. | Solo elige la opción. |
| 6. Consultar a un alumno | Muestra los 3 parciales y el promedio de un alumno. | Escribe su nombre (no importan mayúsculas ni minúsculas). |
| 7. Ver alumnos en riesgo | Lista a los alumnos con promedio menor a 6, del más bajo al más alto. | Solo elige la opción. |
| 8. Exportar reporte a Excel | Crea el archivo `reporte_grupo.csv` con todos los alumnos, del promedio más bajo al más alto. | Elige la opción y abre `data/reporte_grupo.csv` con doble clic: se abre en Excel. |
| 9. Estadísticas del grupo | Muestra cuántos aprueban y reprueban, el porcentaje de aprobación, el promedio grupal y quién tiene el promedio más alto y más bajo. | Solo elige la opción. |
| 10. Corregir una calificación | Cambia un solo parcial que capturaste mal, sin capturar todo otra vez. | Escribe el nombre del alumno, el número de parcial (1, 2 o 3) y la nueva calificación (0 a 10). |
| 11. Buscar alumno por matrícula | Muestra al alumno con esa matrícula: su nombre, parciales y promedio. | Escribe la matrícula (no importan mayúsculas ni minúsculas). |
| 12. Asignar matrícula a alumno | Guarda o cambia la matrícula de un alumno ya registrado (no se puede repetir). | Escribe el nombre del alumno y su matrícula. |
| 13. Ver alumnos por grupo | Muestra a los alumnos separados por grupo y especialidad, con cuántos hay en cada uno. | Escribe un grupo (ej. 3AM) o deja vacío para ver todos. |
| 14. Asignar grupo y especialidad | Cambia el grupo y la especialidad de un alumno. Sirve para los alumnos registrados antes (aparecen como SIN GRUPO). | Escribe el nombre, el grupo y la especialidad. |
| 0. Salir | Cierra CalifiApp. | Tus datos ya quedaron guardados. |

## 3. ¿Dónde quedan mis datos?

- Tus alumnos y calificaciones se guardan solos en la carpeta `data`, en el archivo `califiapp.json`. No lo borres.
- El reporte para Excel queda en `data/reporte_grupo.csv`; se vuelve a crear cada vez que usas la opción 8.
- En modo ejemplo (`--ejemplo`) no se guarda nada: tus datos reales están a salvo.
- Respalda la carpeta **califiapp** completa en una USB o en la nube al terminar de trabajar.

## 4. Si algo sale mal

| Mensaje | Qué hacer |
|---------|-----------|
| No se pudo exportar: cierra reporte_grupo.csv en Excel y vuelve a intentar. | El reporte está abierto en Excel. Ciérralo y elige otra vez la opción 8. |
| ¡Cuidado! data/califiapp.json está dañado. CalifiApp inicia vacía. | El archivo de datos se dañó. No registres nada todavía: restaura tu último respaldo de la carpeta `data`. Si guardas ahora, se perderá el archivo dañado. |
| `python` no se reconoce como un comando | Escribe `py src/main.py` en lugar de `python src/main.py`. Si tampoco funciona, Python no está instalado. |
| Primero captura calificaciones (opción 2). | Aún no hay calificaciones: usa la opción 2 antes de las opciones 3, 4, 7, 8, 9 o 10. |
| No se corrigió: el parcial va de 1 a 3 y la calificación de 0 a 10. | Revisa que escribiste 1, 2 o 3 como parcial y un número entre 0 y 10. |
| No registrado: el grupo X ya tiene 30 alumnos. | Ese grupo está lleno. Registra al alumno en otro grupo. |
| Opción no válida. Escribe un número del 0 al 14. | Escribe solo el número de una opción del menú. |
