# Proyecto: Gestión de Nóminas en Python

Este proyecto implementa:

- CRUD de empleados con persistencia en `empleados.json` (JSON en disco).
- Generación automática de una nómina mensual (`nomina_YYYYMM.json`).
- Cálculo detallado por empleado (sueldo, bono, préstamo, IESS, ingresos, descuentos y neto).
- Consolidación de totales en `Nomina`.
- Consultas/estadísticas usando `lambdas`, `map`, `filter`, `reduce`, `comprehensions` y **decoradores**.
- POO avanzada (clases abstractas/repositorios, protocolos/tipado, funciones internas, clases anidadas).

## Estructura

```
nomina_project/
├─ empleados.json                      # Datos de ejemplo
├─ nomina/
│  ├─ __init__.py
│  ├─ models.py
│  ├─ repos.py
│  ├─ decorators.py
│  ├─ services.py
│  └─ stats.py
└─ cli.py                              # Interfaz de consola simple
```

## Requisitos
Python 3.10+ (tipos y `match` opcional). No requiere librerías externas.

## Uso rápido

1) Abrir una terminal en la carpeta del proyecto y ejecutar:

```bash
python cli.py
```

2) Opciones principales:
- CRUD de empleados (crear/listar/actualizar/eliminar).
- Generar nómina para un `YYYYMM` (por ej. 202401).
- Ver estadísticas de la última nómina generada (o indicar un `YYYYMM`).

También puedes usarlo desde código Python:

```python
from nomina.repos import JSONRepositorioEmpleados
from nomina.services import PayrollService
from nomina.stats import total_empleados, total_neto

repo = JSONRepositorioEmpleados("empleados.json")
service = PayrollService(repo)
nomina = service.generar_nomina("202401")  # crea nomina_202401.json
print(total_empleados(nomina), total_neto(nomina))
```

## Nota sobre IESS
Se usa el 9.45% (0.0945) del sueldo como aporte personal al IESS (redondeado a 2 decimales) tal como solicita el enunciado.
