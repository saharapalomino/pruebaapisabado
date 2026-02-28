def acceder_plataforma(documento_bd, contraseña_bd, numeroIntentos):
    for intento in range (1,numeroIntentos+1):
        documento_digitado=input("Documento: ")
        contraseña_digitada=input("contraseña: ")

        if documento_digitado==documento_bd  and contraseña_digitada ==contraseña_bd:
            print("Bienvenido 🐦‍🔥")
        return True

    else :
             print ("ups revisa 😣")
        

    return False

acceder_plataforma("123", "admin", 3)
