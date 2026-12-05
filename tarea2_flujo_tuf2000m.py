"""Módulo de control lógico para el sistema de bombeo hidroeléctrico.

Curso: Lenguajes Interpretados (202037696) - UNAD.
Escenario 3: Sensor Ultrasónico de Nivel Microsonic mic+340/IU/TC.
Autor: Heiber Alexis Vega Prada.
"""

import time


def ejecutar_control_bombeo():
    """Ejecuta el lazo principal de supervisión y control de nivel."""
    sistema_activo = True
    nivel_agua = 10

    print("=== INICIANDO SISTEMA DE CONTROL DE BOMBEO ===")

    while sistema_activo:
        print(f"\n[SENSADO] Lectura actual: {nivel_agua}%")

        # 1. Chequeo de seguridad: falla de hardware en 0% o 100%
        if nivel_agua <= 0 or nivel_agua >= 100:
            print("[ALERTA] Error crítico: Lectura fuera de rango")
            print("[PLANTA] Disparando paro de emergencia...")
            sistema_activo = False

        # 2. Tanque por debajo del mínimo (< 15%): enciende bomba
        elif nivel_agua < 15:
            print("[ESTADO] Nivel crítico bajo (<15%). Bomba: ENCENDIDA")
            nivel_agua += 5

        # 3. Rango de trabajo normal (15% a 85%): operación estable
        elif 15 <= nivel_agua <= 85:
            print("[ESTADO] Nivel óptimo (15%-85%). Bomba: TRABAJANDO")
            nivel_agua += 2

        # 4. Tanque casi lleno (> 85%): apaga bomba para descarga
        else:
            print("[ESTADO] Nivel alto (>85%). Bomba: APAGADA")
            nivel_agua -= 4

        time.sleep(1)

    print("\n=== SISTEMA DETENIDO EN FORMA SEGURA ===")


if __name__ == "__main__":
    ejecutar_control_bombeo()
