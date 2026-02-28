# register_employees.py
# Función para registrar empleados del proyecto de medición de nivel de agua

import hashlib
from dataclasses import dataclass


@dataclass
class employee:
    id: int
    name: str
    document: str
    password_hash: str


def register_employees(num_employees: int) -> list[employee]:
    """
    Registra un número x de empleados de forma interactiva.

    Args:
        num_employees: Número de empleados a registrar

    Returns:
        Lista de empleados registrados con id, nombre, documento y contraseña (hash)
    """
    employee_list = []

    print(f"\n{'='*50}")
    print(f"  REGISTRO DE EMPLEADOS")
    print(f"{'='*50}")
    print(f"Registrando {num_employees} empleado(s)...\n")

    for i in range(1, num_employees + 1):
        print(f"--- Empleado #{i} ---")

        name = input("  Nombre: ").strip()
        document = input("  Documento (cédula/pasaporte): ").strip()
        password = input("  Contraseña: ").strip()

        password_hash = hashlib.sha256(password.encode()).hexdigest()

        new_employee = employee(
            id=i,
            name=name,
            document=document,
            password_hash=password_hash
        )

        employee_list.append(new_employee)
        print(f"  ✓ Empleado '{name}' registrado exitosamente!\n")

    print(f"\n{'='*50}")
    print(f"  LISTA DE EMPLEADOS REGISTRADOS")
    print(f"{'='*50}")
    for emp in employee_list:
        print(f"  ID: {emp.id} | Nombre: {emp.name} | Documento: {emp.document} | Hash: {emp.password_hash[:16]}...")
    print(f"{'='*50}\n")

    return employee_list


# ── Ejecución standalone ──────────────────────────────────────────────────────
if __name__ == "__main__":
    cantidad = int(input("¿Cuántos empleados desea registrar? "))
    empleados = register_employees(cantidad)
    print(f"\nTotal empleados registrados: {len(empleados)}")
