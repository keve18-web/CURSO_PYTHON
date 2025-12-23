from mundo_pc.computadora import Computadora
from mundo_pc.monitor import Monitor
from mundo_pc.orden import Orden
from mundo_pc.raton import Raton
from mundo_pc.teclado import Teclado

print('*** Mundo PC ***')
# Objeto computadora1
teclado1 = Teclado('HP', 'Bluetooh')
raton1 = Raton('HP', 'Bluetooh')
monitor1 = Monitor('HP',50)
computadora1 = Computadora('HP', monitor1, teclado1,raton1)

teclado2 = Teclado('LG', 'USB')
raton2 = Raton('Logitech', 'USB')
monitor2 = Monitor('LG', 50)
computadora2 = Computadora('HP', monitor2, teclado2, raton2)

# Crear la lista de computadoras
computador1 = [computadora1, computadora2]
orden1 = Orden(computador1)
#print(orden1)

teclado3 = Teclado('DELL', 'USB')
raton3 = Raton('DELL', 'Bluetooh')
monitor3 = Monitor('SAMSUNG', 27)
computadora3 = Computadora('DELL', monitor3, teclado3, raton3)

orden1.agregar_computadora(computadora3)
print(orden1)