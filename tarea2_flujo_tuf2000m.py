# UNAD - Lenguajes Interpretados
# Escenario 3: Sistema de Bombeo Hidroeléctrico Microsonic mic+340/IU/TC
# Autor: HEIBER ALEXIS VEGA PRADA

import time

def ejecutar_control_bombeo():
    
    #Controlador principal para el nivel del tanque de la planta.
    # Estado inicial de la planta y nivel base del tanque (%)
    sistema_activo = True
    nivel_agua = 10

    print("=== INICIANDO SISTEMA DE CONTROL DE BOMBEO ===")

    while sistema_activo:
        print(f"\n[SENSADO] Lectura actual: {nivel_agua}%")

        # 1. Chequeo de seguridad: Si el sensor da 0% o 100%, falla de hardware
        if nivel_agua <= 0 or nivel_agua >= 100:
            print("[ALERTA] Error crítico: Lectura fuera de rango")
            print("[PLANTA] Disparando paro de emergencia por seguridad...")
            sistema_activo = False

        # 2. Tanque por debajo del mínimo (< 15%): Prende bomba
        elif nivel_agua < 15:
            print("[ESTADO] Nivel crítico bajo (<15%). Bomba: ENCENDIDA")
            nivel_agua += 5  # El tanque empieza a llenar

        # 3. Rango de trabajo normal (15% a 85%):
        elif 15 <= nivel_agua <= 85:
            print("[ESTADO] Nivel óptimo (15%-85%). Bomba: TRABAJANDO")
            nivel_agua += 2  # Flujo regular de proceso

        # 4. Tanque casi lleno (> 85%):
        else:
            print("[ESTADO] Nivel alto (>85%). Bomba: APAGADA")
            nivel_agua -= 4  # Descarga por consumo

        # Tiempo entre lecturas de muestreo (1 segundo)
        time.sleep(1)

    print("\n=== SISTEMA DETENIDO EN FORMA SEGURA ===")

# Bloque de ejecución principal
if __name__ == "__main__":
    ejecutar_control_bombeo()
