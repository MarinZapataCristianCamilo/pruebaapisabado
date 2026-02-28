def calcular_Promedio(medidas):
    """Calcula el promedio de las medidas"""
    return sum(medidas) / len(medidas) if medidas else 0


def clasificar_NivelAgua(nivel_Promedio):
    if nivel_Promedio > 0 and nivel_Promedio <= 250:
        print(f"Nivel de agua: Bajo, el nivel fue: {nivel_Promedio}")
    elif nivel_Promedio > 250 and nivel_Promedio <= 400:
        print(f"Nivel de agua: Medio, el nivel fue: {nivel_Promedio}")
    elif nivel_Promedio > 400:
        print(f"Nivel de agua: Alto, el nivel fue: {nivel_Promedio}")
    else:
        print("nivel de agua: No válido")


# Programa principal
medidas = []

try:
    cantidad = int(input("¿Cuántas medidas recolectará? "))
    
    for i in range(cantidad):
        try:
            medida = float(input(f"Ingrese medida {i+1}: "))
            medidas.append(medida)
        except:
            print("❌ Error: Ingrese un número válido")
    
    if medidas:
        promedio = calcular_Promedio(medidas)
        print(f"\nPromedio: {promedio:.2f}")
        clasificar_NivelAgua(promedio)

except:
    print("❌ Error: Ingrese datos válidos")


