from __future__ import annotations
from functools import reduce
from typing import List
from .models import Nomina, DetalleNomina

def total_empleados(nomina: Nomina) -> int:
    return len(nomina.detalles)

def total_neto(nomina: Nomina) -> float:
    netos = [d.neto for d in nomina.detalles]  # list comprehension
    return reduce(lambda a, b: a + b, netos, 0.0)

def promedio_sueldos(nomina: Nomina) -> float:
    sueldos = list(map(lambda d: d.sueldo, nomina.detalles))
    return (sum(sueldos) / len(sueldos)) if sueldos else 0.0

def empleados_con_sueldo_mayor_a(nomina: Nomina, monto: float) -> List[DetalleNomina]:
    return list(filter(lambda d: d.sueldo > monto, nomina.detalles))

def empleado_mayor_neto(nomina: Nomina) -> DetalleNomina | None:
    return max(nomina.detalles, key=lambda d: d.neto, default=None)

def empleado_menor_neto(nomina: Nomina) -> DetalleNomina | None:
    return min(nomina.detalles, key=lambda d: d.neto, default=None)
