"""
Sensor de Nivel de Agua - Simulador de Represa
Recolecta muestras del nivel de agua dentro de un rango definido
"""

import random
from datetime import datetime


def sensor_represa():
    """Simula un sensor de nivel de agua en una represa y retorna las medidas"""
    
    print("\n" + "="*60)
    print("SENSOR DE NIVEL DE AGUA - SIMULADOR DE REPRESA")
    print("="*60)
    
    # Configurar rango de mediciones
    print("\n--- Configuración del Sensor ---")
    
    while True:
        try:
            nivel_minimo = float(input("\nIngrese nivel mínimo de agua (metros): ").strip())
            nivel_maximo = float(input("Ingrese nivel máximo de agua (metros): ").strip())
            
            if nivel_minimo >= nivel_maximo:
                print("❌ Error: El nivel mínimo debe ser menor que el máximo")
                continue
            break
        except ValueError:
            print("❌ Error: Ingrese valores numéricos válidos")
    
    # Solicitar cantidad de muestras
    while True:
        try:
            cantidad_muestras = int(input("Ingrese cantidad de muestras a recolectar: ").strip())
            if cantidad_muestras <= 0:
                print("❌ Error: La cantidad debe ser mayor a 0")
                continue
            break
        except ValueError:
            print("❌ Error: Ingrese un número entero válido")
    
    # Recolectar muestras
    medidas = []
    
    print(f"\n{'='*60}")
    print(f"RECOLECTANDO {cantidad_muestras} MUESTRAS")
    print(f"Rango: {nivel_minimo}m - {nivel_maximo}m")
    print(f"{'='*60}\n")
    
    for i in range(1, cantidad_muestras + 1):
        # Simular lectura del sensor con pequeña variación
        medida = round(random.uniform(nivel_minimo, nivel_maximo), 2)
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        medidas.append(medida)
        
        print(f"Muestra {i:3d} | Hora: {timestamp} | Nivel: {medida:7.2f}m")
    
    return medidas


if __name__ == "__main__":
    medidas = sensor_represa()
    print(f"\n✅ Medidas recolectadas: {medidas}")


