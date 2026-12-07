
# MiBolsillo

MiBolsillo es una aplicación en Python para registrar y consultar gastos personales y calcular el total gastado.
## Funcionalidades

- Registrar gastos.
- Ingresar descripción, categoría y valor.
- Validar que los datos sean correctos.
- Guardar los gastos en un archivo de texto.
- Mostrar un menú para navegar por el programa.

## Requisitos

- Tener Python instalado.

## Cómo ejecutar el programa

1. Descargar o clonar el repositorio.
2. Abrir la carpeta del proyecto.
3. Ejecutar el siguiente comando:

```bash
python main.py
```

## Integrantes

- Santiago Ortega: estructura inicial y registro de gastos.
- Zareth Sofía: desarrollo de funcionalidades de consulta y totalización.

## Tecnologías utilizadas

- Python
- Git
- GitHub
## Consultar los gastos

- **Opción 2: Listar gastos.** Muestra la descripción, la categoría y el valor de cada gasto. Si no hay registros, muestra un aviso.
- **Opción 3: Mostrar total.** Suma los valores de todos los gastos guardados.

### Pruebas de consulta

| Prueba | Resultado |
| --- | --- |
| Listar sin gastos | No hay gastos registrados. |
| Registrar Café, categoría Comida, por 3500 y listar | Café aparece en la lista por $3500.00. |
| Registrar Pan por 2500 y consultar el total | Total gastado: $6000.00. |

Los gastos de prueba de `gastos.txt` se quedan en la copia local y no se suben a GitHub.
## Evidencias de Git

- [Clonación de prueba en una carpeta aparte](evidencias/Clone.jpg)
- [Creación de la rama `feature/listar-total`](evidencias/Creaci%C3%B3n-rama.jpg)
- [Publicación de la rama `main`](evidencias/Push-main.jpg)
- [Capturas de pull, conflicto, resolución, merge y revert](evidencias/)

### Conflicto y merge

Los dos cambiamos la misma frase del README. No elegimos solo Current ni solo Incoming porque cada versión aportaba algo distinto, y aceptar ambas tal cual habría repetido la introducción. Las combinamos en una sola frase que explica que MiBolsillo sirve para registrar y consultar gastos personales y calcular el total. Guardamos la resolución en el commit `957b22c` y la integramos en `main`.

### Revert

Santiago actualizó su copia con `git pull` y usó `git revert a6a34b2` para quitar un mensaje temporal de prueba. Eso creó el commit `1d705b7` sin borrar el historial.