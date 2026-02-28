# generate_water_level_list.py
# Genera 200 muestras aleatorias del nivel del agua en un rango de 0 a 200

import random
from dataclasses import dataclass


@dataclass
class water_measurement:
    measurement_id: int
    level: float
    range_start: float
    range_end: float


def generate_water_level_list() -> list[water_measurement]:
    """
    Genera una lista de 200 medidas aleatorias del nivel del agua.
    Rango fijo: 0.0 m  a  200.0 m

    Returns:
        Lista de 200 objetos water_measurement con niveles aleatorios
    """
    RANGE_START      = 0.0
    RANGE_END        = 200.0
    NUM_MEASUREMENTS = 200

    measurements_list = []

    for i in range(1, NUM_MEASUREMENTS + 1):
        level = round(random.uniform(RANGE_START, RANGE_END), 2)
        measurements_list.append(
            water_measurement(
                measurement_id=i,
                level=level,
                range_start=RANGE_START,
                range_end=RANGE_END
            )
        )

    print(f"\n{'='*50}")
    print(f"  MEDIDAS ALEATORIAS - NIVEL DEL AGUA")
    print(f"{'='*50}")
    print(f"  Rango   : {RANGE_START} m  ->  {RANGE_END} m")
    print(f"  Total   : {NUM_MEASUREMENTS} muestras\n")
    for m in measurements_list:
        print(f"  ID: {m.measurement_id:>3} | Nivel: {m.level:.2f} m")
    print(f"{'='*50}\n")

    return measurements_list


# ── Ejecución standalone ──────────────────────────────────────────────────────
if __name__ == "__main__":
    medidas = generate_water_level_list()
    print(f"Total de muestras generadas: {len(medidas)}")
