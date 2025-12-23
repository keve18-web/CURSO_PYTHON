class Monitor:
    contador_monitor = 0

    def __init__(self, marca, tamanio):
        Monitor.contador_monitor += 1
        self.id_monitor = Monitor.contador_monitor
        self.marca = marca
        self.tamanio = tamanio
        #super().__init__(marca, tamanio)
    def __str__(self):
        return (f'ID: {self.id_monitor}, Marca: {self.marca}, '
                f'Tamaño: {self.tamanio}')

# Codigo principal
if __name__ == '__main__':
    monitor1 = Monitor('HP', 29)
    print(monitor1)
    monitor2 = Monitor('DELL', 49)
    print(monitor2)