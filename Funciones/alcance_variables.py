print('*** Alcance de Variables ***')
# VRIABLE GLOBAL
contador_global = 0
def incrementar_contador():
    # DECLARAMOS UNA VARIABLE LOCAL
    contador_local = 0
    #usar variable global
    global contador_global
    # incrementamos la variable global
    contador_global += 1
    #incrementamos la variable local
    contador_local += 1
    #Imprimimos ambos contadores
    print(f'Contador local: {contador_local}')
    print(f'Contador Global: {contador_global}\n')
# Llamamos varias veces la función
incrementar_contador()
incrementar_contador()
incrementar_contador()

print(f'Valor variable global: {contador_global}')