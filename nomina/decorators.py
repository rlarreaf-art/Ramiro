from __future__ import annotations
from functools import wraps
from .models import Empleado

def validar_empleado_entrada(fn):
    """Decorador para validar entradas básicas de Empleado en add/update."""
    @wraps(fn)
    def wrapper(self, empleado: Empleado, *args, **kwargs):
        if not isinstance(empleado, Empleado):
            raise TypeError("Se esperaba una instancia de Empleado")
        if not empleado.cedula or not empleado.cedula.strip():
            raise ValueError("La cédula es obligatoria")
        if not empleado.nombre or not empleado.nombre.strip():
            raise ValueError("El nombre es obligatorio")
        if empleado.sueldo is None or empleado.sueldo <= 0:
            raise ValueError("El sueldo debe ser > 0")
        if not empleado.departamento or not empleado.departamento.strip():
            raise ValueError("El departamento es obligatorio")
        if not empleado.cargo or not empleado.cargo.strip():
            raise ValueError("El cargo es obligatorio")
        return fn(self, empleado, *args, **kwargs)
    return wrapper
