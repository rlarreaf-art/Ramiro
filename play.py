from __future__ import annotations
from typing import Optional
from nomina.repos import JSONRepositorioEmpleados
from nomina.models import Empleado
from nomina.services import PayrollService
from nomina.stats import (
    total_empleados, total_neto, promedio_sueldos,
    empleados_con_sueldo_mayor_a, empleado_mayor_neto, empleado_menor_neto
)

import json, os

EMP_PATH = "empleados.json"

def input_float(msg: str) -> float:
    while True:
        try:
            return float(input(msg).strip())
        except ValueError:
            print("Ingrese un número válido.")

def crear_empleado(repo: JSONRepositorioEmpleados):
    print("== Crear empleado ==")
    e = Empleado(
        cedula=input("Cédula: ").strip(),
        nombre=input("Nombre: ").strip(),
        sueldo=input_float("Sueldo: "),
        departamento=input("Departamento: ").strip(),
        cargo=input("Cargo: ").strip(),
    )
    repo.add(e)
    print("Empleado creado.")

def listar_empleados(repo: JSONRepositorioEmpleados):
    print("== Empleados ==")
    for e in repo.all():
        print(f"{e.cedula} | {e.nombre} | {e.sueldo:.2f} | {e.departamento} | {e.cargo}")

def actualizar_empleado(repo: JSONRepositorioEmpleados):
    print("== Actualizar empleado ==")
    ced = input("Cédula a actualizar: ").strip()
    e = repo.get(ced)
    if not e:
        print("No encontrado")
        return
    nombre = input(f"Nombre [{e.nombre}]: ").strip() or e.nombre
    dep = input(f"Departamento [{e.departamento}]: ").strip() or e.departamento
    cargo = input(f"Cargo [{e.cargo}]: ").strip() or e.cargo
    sueldo_str = input(f"Sueldo [{e.sueldo}]: ").strip()
    sueldo = float(sueldo_str) if sueldo_str else e.sueldo
    repo.update(Empleado(cedula=e.cedula, nombre=nombre, sueldo=sueldo, departamento=dep, cargo=cargo))
    print("Empleado actualizado.")

def eliminar_empleado(repo: JSONRepositorioEmpleados):
    print("== Eliminar empleado ==")
    ced = input("Cédula a eliminar: ").strip()
    try:
        repo.delete(ced)
        print("Empleado eliminado.")
    except ValueError as ex:
        print(str(ex))

def generar_nomina(service):
    aniomes = input("Ingrese YYYYMM: ")
    nomina = service.generar_nomina(aniomes)
    print(f"Nómina generada: nomina_{aniomes}.json")
    print(nomina.resumen())
    print("--- Detalles por empleado ---")
    for d in nomina.detalles:
        print(f"{d.id}) {d.empleado.nombre} | Sueldo: {d.sueldo} | "
              f"Bono: {d.bono} | Ingresos: {d.tot_ing} | "
              f"IESS: {d.iess} | Préstamo: {d.prestamo} | "
              f"Descuentos: {d.tot_des} | Neto: {d.neto}")

def ver_estadisticas():
    aniomes = input("Ingrese YYYYMM (o vacío para último archivo): ").strip()
    archivo = None
    if aniomes:
        archivo = f"nomina_{aniomes}.json"
    else:
        # try encontrar el más reciente por nombre
        candidatos = [f for f in os.listdir('.') if f.startswith('nomina_') and f.endswith('.json')]
        archivo = max(candidatos) if candidatos else None

    if not archivo or not os.path.exists(archivo):
        print("No hay nómina para mostrar.")
        return

    with open(archivo, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Reconstruimos un objeto-like simple para estadísticas
    class D:
        def __init__(self, dd): self.__dict__.update(dd)

    class NominaLike:
        def __init__(self, data):
            self.detalles = [D(d) for d in data["detalles"]]

    nomina_like = NominaLike(data)

    print("== Estadísticas ==")
    print("Total empleados:", total_empleados(nomina_like))
    print("Total neto pagado:", round(total_neto(nomina_like), 2))
    print("Promedio de sueldos:", round(promedio_sueldos(nomina_like), 2))
    altos = empleados_con_sueldo_mayor_a(nomina_like, 1000.0)
    print("Empleados con sueldo > 1000:", len(altos))
    mayor = empleado_mayor_neto(nomina_like)
    menor = empleado_menor_neto(nomina_like)
    if mayor: print("Empleado mayor neto:", mayor.empleado)
    if menor: print("Empleado menor neto:", menor.empleado)

def menu():
    repo = JSONRepositorioEmpleados(EMP_PATH)
    service = PayrollService(repo)
    opciones = {
        "1": lambda: crear_empleado(repo),
        "2": lambda: listar_empleados(repo),
        "3": lambda: actualizar_empleado(repo),
        "4": lambda: eliminar_empleado(repo),
        "5": lambda: generar_nomina(service),
        "6": ver_estadisticas,
        "0": lambda: print("Hasta luego"),
    }
    while True:
        print("\n--- Menú Nómina ---")
        print("1) Crear empleado")
        print("2) Listar empleados")
        print("3) Actualizar empleado")
        print("4) Eliminar empleado")
        print("5) Generar nómina (YYYYMM)")
        print("6) Ver estadísticas")
        print("0) Salir")
        op = input("Opción: ").strip()
        accion = opciones.get(op)
        if not accion:
            print("Opción inválida")
            continue
        accion()
        if op == "0":
            break

if __name__ == "__main__":
    menu()
