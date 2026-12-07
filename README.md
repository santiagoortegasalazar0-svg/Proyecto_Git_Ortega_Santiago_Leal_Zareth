
# MiBolsillo

MiBolsillo es un programa desarrollado en Python que permite llevar un registro sencillo de los gastos personales.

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