"""
Sistema de Registro de Empleados
Permite registrar empleados indefinidamente con id, nombre, documento y contraseña
"""

empleados = []
id_contador = 1

def registrar_empleados():
    """Registra empleados indefinidamente"""
    global id_contador
    
    print("\n" + "="*50)
    print("SISTEMA DE REGISTRO DE EMPLEADOS")
    print("="*50)
    
    while True:
        print("\n--- Nuevo Registro ---")
        
        try:
            # Solicitar ID
            while True:
                id_input = input("\nIngrese ID del empleado (o presione Enter para autogenerar): ").strip()
                
                if not id_input:
                    id_empleado = id_contador
                    id_contador += 1
                else:
                    try:
                        id_empleado = int(id_input)
                    except ValueError:
                        print("❌ Error: El ID debe ser un número entero")
                        continue
                
                if any(emp['id'] == id_empleado for emp in empleados):
                    print(f"❌ Error: El ID {id_empleado} ya existe")
                    continue
                break
            
            # Solicitar nombre
            while True:
                nombre = input("Ingrese nombre del empleado: ").strip()
                if not nombre or len(nombre) < 3:
                    print("❌ Error: El nombre debe tener al menos 3 caracteres")
                    continue
                break
            
            # Solicitar documento
            while True:
                documento = input("Ingrese documento de identidad: ").strip()
                if not documento or len(documento) < 5:
                    print("❌ Error: El documento debe tener al menos 5 caracteres")
                    continue
                if any(emp['documento'] == documento for emp in empleados):
                    print("❌ Error: Este documento ya existe")
                    continue
                break
            
            # Solicitar contraseña
            while True:
                contraseña = input("Ingrese contraseña (mínimo 6 caracteres): ").strip()
                if len(contraseña) < 6:
                    print("❌ Error: La contraseña debe tener al menos 6 caracteres")
                    continue
                break
            
            # Agregar empleado a la lista
            empleado = {
                'id': id_empleado,
                'nombre': nombre,
                'documento': documento,
                'contraseña': contraseña
            }
            
            empleados.append(empleado)
            print(f"\n✅ Empleado registrado exitosamente")
            print(f"   ID: {id_empleado} | Nombre: {nombre} | Documento: {documento}")
            
            # Preguntar si continuar
            while True:
                continuar = input("\n¿Desea registrar otro empleado? (s/n): ").strip().lower()
                if continuar in ['s', 'n']:
                    break
                print("❌ Ingrese 's' para sí o 'n' para no")
            
            if continuar == 'n':
                print(f"\n📊 Total de empleados registrados: {len(empleados)}")
                print("👋 ¡Gracias por usar el sistema!")
                break
            
        except KeyboardInterrupt:
            print("\n❌ Registro cancelado por el usuario")
            print(f"📊 Total de empleados registrados: {len(empleados)}")
            break
        except Exception as e:
            print(f"❌ Error inesperado: {e}")


def main():
    """Función principal"""
    registrar_empleados()


if __name__ == "__main__":
    main()
