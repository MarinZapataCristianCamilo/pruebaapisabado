def acceder_plataforma(documento_bd, contraseña_bd, numeroIntentos):
    for intento in range(1,numeroIntentos+1):
        documento_Digitado = input(" documento: ")
        contraseña_Digitada = input(" contraseña: ")
        if documento_Digitado == documento_bd and contraseña_Digitada == contraseña_bd:
            print("Acceso concedido")
            return True
        else:
            print("ups revisar documento o contraseña, intento ")
    return False

acceder_plataforma("123", "admin", 3)