# calculate_water_level_average.py
# Calcula el promedio del nivel del agua a partir de la lista generada

import random
import statistics
from dataclasses import dataclass


@dataclass
class water_measurement:
    measurement_id: int
    level: float
    range_start: float
    range_end: float


def generate_water_level_list() -> list[water_measurement]:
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
    return measurements_list


def calculate_water_level_average(measurements: list[water_measurement]) -> float:
    """
    Calcula el promedio del nivel del agua a partir de una lista de medidas.

    Args:
        measurements: Lista de objetos water_measurement generada previamente

    Returns:
        float (double) con el promedio del nivel del agua
    """
    if not measurements:
        raise ValueError("La lista de medidas no puede estar vacía.")

    levels: list[float] = [m.level for m in measurements]
    average: float = float(statistics.mean(levels))

    print(f"\n{'='*50}")
    print(f"  PROMEDIO - NIVEL DEL AGUA")
    print(f"{'='*50}")
    print(f"  Total de muestras : {len(levels)}")
    print(f"  Nivel mínimo      : {min(levels):.2f} m")
    print(f"  Nivel máximo      : {max(levels):.2f} m")
    print(f"  ➜ PROMEDIO        : {average:.4f} m")
    print(f"{'='*50}\n")

    return average


# ── Ejecución standalone ──────────────────────────────────────────────────────
if __name__ == "__main__":
    medidas = generate_water_level_list()
    promedio = calculate_water_level_average(medidas)
    print(f"Valor retornado (double): {promedio}")

#test
