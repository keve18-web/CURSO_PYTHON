print('***  Sistema de Reserva de Hotel ***')

# Valores establecidos
CUARTO_CON_VISTA = 190.50
CUARTO_SIN_VISTA = 150.50

#Valores solicitados
nombre_cliente = input('Ingrese nombre del cliente: ')
dias_estadia = int(input('Cuantos días estará: '))
con_vista_mar = input('Desea habitación con vista al mar (Si/No)?: ')
con_vista_mar = con_vista_mar.strip().lower() == 'si'

#Cálculo del sistema
if con_vista_mar:
    costo_total = dias_estadia * CUARTO_CON_VISTA
else:
    costo_total = dias_estadia * CUARTO_SIN_VISTA

print(f'''
    ================Detalles de la Reservación================
    Nombre de cliente: {nombre_cliente.strip().upper()}
    Estadía: {dias_estadia} días
    Costo total: S/{costo_total}
    Cuarto con vista al mar: { 'SI' if con_vista_mar else 'NO'}
''')