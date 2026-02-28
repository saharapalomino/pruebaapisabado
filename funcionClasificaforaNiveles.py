def clasificar_nivelagua(nivel_promedio):
    if nivel_promedio > 0 and nivel_promedio <=250:
        print(f"Nivel de agua muy bajo, por favor apague , el nivel fue{nivel_promedio}")

    elif nivel_promedio > 250 and nivel_promedio< 400:
                print(f"Nivel de agua optimo , el nivel fue{nivel_promedio}")

    elif nivel_promedio > 400 :
                print(f"Nivel de agua maximo , el nivel fue{nivel_promedio}")
    else: 
            print("Nivel de agua no permitido")
