# UNAD - Lenguajes Interpretados
# Escenario 3:  Medidor de Flujo Ultrasónico para Hidrocarburos (TUF-2000M)
# Autor: HEIBER ALEXIS VEGA PRADA

# Mapa de memoria Modbus estructurado como diccionario anidado
modbus_tuf = {
    "0x01": {"unit": "m3/h", "multiplier": 0.1, "modbus_type": "Holding"},
    "0x03": {"unit": "m/s", "multiplier": 0.01, "modbus_type": "Input"},
    "0x09": {"unit": "m3", "multiplier": 1.0, "modbus_type": "Holding"}
}

def consultar_registro():
    MAX_INTENTOS = 3
    intentos = 0

    print("--- CONSULTA MODBUS TUF-2000M ---")
    print("Registros: 0x01, 0x03, 0x09\n")

    # Control de iteraciones para evitar desbordamiento
    while intentos < MAX_INTENTOS:
        intentos += 1
        direccion = input(f"[{intentos}/{MAX_INTENTOS}] Dirección (ej. 0x01): ").strip().lower()

        # Acceso seguro con .get() para prevenir KeyError
        registro = modbus_tuf.get(direccion)

        if registro:
            print(f"\n[OK] Datos de {direccion}:")
            print(f"  • Unidad: {registro.get('unit')}")
            print(f"  • Escala: {registro.get('multiplier')}")
            print(f"  • Tipo:   {registro.get('modbus_type')}\n")
            break
        else:
            print("[ERROR] Dirección no encontrada.\n")

    if intentos == MAX_INTENTOS and not registro:
        print("[SEGURIDAD] Máximo de intentos alcanzado. Fin del proceso.")

if __name__ == "__main__":
    consultar_registro()
