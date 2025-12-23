class Snack:
    contador_snaks = 0
    def __init__(self, nombre = '', precio = 0.0):
        Snack.contador_snaks += 1
        self.id_snack = Snack.contador_snaks
        self._nombre = nombre
        self._precio = precio
    def __str__(self):
        return (f'Snack: id_snack = {self.id_snack}, nombre = {self._nombre},'
                f'precio = {self._precio}')

    def escribir_snack(self):
        return f'{self.id_snack},{self._nombre},{self._precio}'