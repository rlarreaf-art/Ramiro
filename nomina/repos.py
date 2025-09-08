from __future__ import annotations
from abc import ABC, abstractmethod
from typing import List, Optional
import json, os

from .models import Empleado
from .decorators import validar_empleado_entrada

class RepositorioEmpleados(ABC):
    @abstractmethod
    def all(self) -> List[Empleado]: ...
    @abstractmethod
    def get(self, cedula: str) -> Optional[Empleado]: ...
    @abstractmethod
    def add(self, empleado: Empleado) -> None: ...
    @abstractmethod
    def update(self, empleado: Empleado) -> None: ...
    @abstractmethod
    def delete(self, cedula: str) -> None: ...
    @abstractmethod
    def save(self) -> None: ...


class JSONRepositorioEmpleados(RepositorioEmpleados):
    def __init__(self, path: str = "empleados.json"):
        self.path = path
        self._empleados: List[Empleado] = []
        self._load()

    def _load(self) -> None:
        if not os.path.exists(self.path):
            self._empleados = []
            return
        with open(self.path, "r", encoding="utf-8") as f:
            data = json.load(f)
            self._empleados = [Empleado(**e) for e in data]

    def save(self) -> None:
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump([e.__dict__ for e in self._empleados], f, ensure_ascii=False, indent=2)

    def all(self) -> List[Empleado]:
        return list(self._empleados)

    def get(self, cedula: str) -> Optional[Empleado]:
        return next((e for e in self._empleados if e.cedula == cedula), None)

    @validar_empleado_entrada
    def add(self, empleado: Empleado) -> None:
        if self.get(empleado.cedula):
            raise ValueError(f"Ya existe un empleado con cédula {empleado.cedula}")
        self._empleados.append(empleado)
        self.save()

    @validar_empleado_entrada
    def update(self, empleado: Empleado) -> None:
        for i, e in enumerate(self._empleados):
            if e.cedula == empleado.cedula:
                self._empleados[i] = empleado
                self.save()
                return
        raise ValueError(f"No existe un empleado con cédula {empleado.cedula}")

    def delete(self, cedula: str) -> None:
        before = len(self._empleados)
        self._empleados = [e for e in self._empleados if e.cedula != cedula]
        if len(self._empleados) == before:
            raise ValueError(f"No existe un empleado con cédula {cedula}")
        self.save()
