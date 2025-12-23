from mundo_pc.monitor import Monitor
from mundo_pc.raton import Raton
from mundo_pc.teclado import Teclado


class Computadora:
    contador_compitadora = 0
    def __init__(self, nombre, monitor, teclado, raton):
        Computadora.contador_compitadora += 1
        self.id_computadora = Computadora.contador_compitadora
        self.nombre = nombre
        self.monitor = monitor
        self.teclado = teclado
        self.raton = raton

    def __str__(self):
        return (f'''{self.nombre}: {self.id_computadora}
                Monitor: {self.monitor}'
                Teclado: {self.teclado}
                Raton: {self.raton}''')

# Codigo principal
if __name__ == '__main__':
    teclado1 = Teclado('HP', 'Bluetooh')
    raton1 = Raton('HP', 'Bluetooh')
    monitor1 = Monitor('HP',50)
    computadora1 = Computadora('HP', monitor1, teclado1,raton1)
    print(computadora1)

    teclado2 = Teclado('LG', 'USB')
    raton2 = Raton('Logitech', 'USB')
    monitor2 = Monitor('LG', 50)
    computadora2 = Computadora('HP', monitor2, teclado2, raton2)
    print(computadora2)