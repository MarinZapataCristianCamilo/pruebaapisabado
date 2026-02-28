"""
Calculador de Promedio de Nivel de Agua
Utiliza datos del sensor de NivelAgua.py
"""

from NivelAgua import sensor_represa


def calcular_promedioAgua(medidas):
    """
    Calcula el promedio del nivel de agua
    
    Args:
        medidas: Lista de mediciones del nivel de agua
    
    Returns:
        float: Promedio del nivel de agua
    """
    if not medidas:
        return 0
    
    promedio = sum(medidas) / len(medidas)
    return promedio


# Recolectar medidas del sensor
print("="*60)
print("OBTENER MEDICIONES Y CALCULAR PROMEDIO")
print("="*60)

medidas_agua = sensor_represa()

# Calcular promedio
if medidas_agua:
    promedio = calcular_promedioAgua(medidas_agua)
    
    # Mostrar resultados
    print(f"\n{'='*60}")
    print("ANÁLISIS DE ESTAD: ÍSTICAS")
    print(f"{'='*60}\n")
    print(f"Mediciones recolectadas: {medidas_agua}")
    print(f"\n✅ Promedio del nivel de agua: {promedio:.2f} metros")
    print(f"⬆️  Máximo: {max(medidas_agua):.2f}m")
    print(f"⬇️  Mínimo: {min(medidas_agua):.2f}m")
    print(f"📊 Total de muestras: {len(medidas_agua)}")
else:
    print("\n❌ No se obtuvieron medidas")