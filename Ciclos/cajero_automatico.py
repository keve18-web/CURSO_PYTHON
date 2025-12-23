print('***  Sistema Cajero Automatico ***')
saldo_inicial = 1000
salir = False

while not salir:
    print(f'''
                Menú:
                    1. Realizar Deposito
                    2. Realizar Retiro
                    3. Consultar Saldo
                    4. Salir
                ''')
    opcion = int(input('Ingrese una opción (1-4): '))
    if opcion == 1:
        deposito = int(input('Ingrese un monto a depositar: '))
        saldo_inicial = saldo_inicial + deposito
        mensaje = 'El saldo total después del depósito:', saldo_inicial
    elif opcion == 2:
        retiro  = int(input('Ingrese monto a retirar: '))
        if retiro <= saldo_inicial:
            saldo_inicial = saldo_inicial - retiro
            mensaje = 'El saldo después de su retiro es:', saldo_inicial
        else: mensaje = 'No tiene saldo suficiente para retirar'
    elif opcion == 3:
        mensaje = 'Su saldo es de:', saldo_inicial
    elif opcion == 4:
        mensaje = 'Esta saliendo del sistema del cajero'
        salir = True
    else: mensaje = 'Opción Invalida...'
    print(f'Respuesta del sistema: {mensaje}')