from __future__ import annotations
from dataclasses import dataclass
from functools import reduce
from typing import List

@dataclass
class Empleado:
    cedula: str
    nombre: str
    sueldo: float
    departamento: str
    cargo: str


class DetalleNomina:
    def __init__(self, id: int, empleado: Empleado, sueldo: float, bono: float, prestamo: float):
        self.id = id
        self.empleado = empleado
        self.sueldo = float(sueldo)
        self.bono = float(bono)

        # Cálculos por empleado
        self.tot_ing = self.sueldo + self.bono
        self.iess = round(self.sueldo * 0.0945, 2)
        self.prestamo = float(prestamo)
        self.tot_des = self.iess + self.prestamo
        self.neto = round(self.tot_ing - self.tot_des, 2)

    def to_dict_for_json(self) -> dict:
        # El enunciado pide el nombre (string), no el objeto empleado
        return {
            "id": self.id,
            "empleado": self.empleado.nombre,
            "sueldo": self.sueldo,
            "bono": self.bono,
            "tot_ing": self.tot_ing,
            "iess": self.iess,
            "prestamo": self.prestamo,
            "tot_des": self.tot_des,
            "neto": self.neto,
        }


class Nomina:
    BONO: float = 50.0
    PRESTAMO: float = 20.0

    def __init__(self, id: int, aniomes: str):
        self.id = id
        self.aniomes = aniomes
        self.tot_ing: float = 0.0
        self.tot_des: float = 0.0
        self.neto: float = 0.0
        self.detalles: List[DetalleNomina] = []

    class Resumen:
        def __init__(self, cantidad_empleados: int, tot_ing: float, tot_des: float, neto: float):
            self.cantidad_empleados = cantidad_empleados
            self.tot_ing = tot_ing
            self.tot_des = tot_des
            self.neto = neto

        def __repr__(self) -> str:
            return (f"Resumen(cant_empleados={self.cantidad_empleados}, "
                    f"tot_ing={self.tot_ing:.2f}, tot_des={self.tot_des:.2f}, neto={self.neto:.2f})")

    def agregar_detalle(self, detalle: DetalleNomina) -> None:
        self.detalles.append(detalle)

    def consolidar(self) -> None:
        # Calcular totales a partir de cada detalle (por empleado)
        self.tot_ing = reduce(lambda acc, d: acc + d.tot_ing, self.detalles, 0.0)
        self.tot_des = reduce(lambda acc, d: acc + d.tot_des, self.detalles, 0.0)
        self.neto = round(self.tot_ing - self.tot_des, 2)

    def resumen(self) -> "Nomina.Resumen":
        return Nomina.Resumen(len(self.detalles), self.tot_ing, self.tot_des, self.neto)

    def to_json_obj(self) -> dict:
        return {
            "id": self.id,
            "aniomes": self.aniomes,
            "tot_ing": round(self.tot_ing, 2),
            "tot_des": round(self.tot_des, 2),
            "neto": round(self.neto, 2),
            "detalles": [d.to_dict_for_json() for d in self.detalles],
        }
