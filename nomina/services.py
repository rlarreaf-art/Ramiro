from __future__ import annotations
import json, os
from typing import List

from .models import Empleado, DetalleNomina, Nomina
from .repos import RepositorioEmpleados

class PayrollService:
    def __init__(self, repo: RepositorioEmpleados):
        self.repo = repo
        self._ultimo_id_nomina = 0  # generador simple en memoria

    def _next_nomina_id(self) -> int:
        self._ultimo_id_nomina += 1
        return self._ultimo_id_nomina

    def generar_nomina(self, aniomes: str) -> Nomina:
        empleados: List[Empleado] = self.repo.all()
        nomina = Nomina(id=self._next_nomina_id(), aniomes=aniomes)

        # Generar un DetalleNomina por cada empleado
        for idx, emp in enumerate(empleados, start=1):
            detalle = DetalleNomina(
                id=idx,
                empleado=emp,
                sueldo=emp.sueldo,
                bono=Nomina.BONO,
                prestamo=Nomina.PRESTAMO,
            )
            nomina.agregar_detalle(detalle)

        # Consolidar totales y guardar en JSON
        nomina.consolidar()
        self._guardar_nomina_json(nomina)
        return nomina

    def _guardar_nomina_json(self, nomina: Nomina) -> None:
        payload = nomina.to_json_obj()

        # Guardar junto al archivo de empleados.json si es posible
        base_dir = os.path.dirname(os.path.abspath(getattr(self.repo, "path", ".")))
        nombre_archivo = os.path.join(base_dir, f"nomina_{nomina.aniomes}.json")

        with open(nombre_archivo, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)
