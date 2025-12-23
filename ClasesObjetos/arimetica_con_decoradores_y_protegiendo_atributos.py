class Arimetica:
    def __init__(self,valor1 = None, valor2 = None):
        self._valor1 = valor1
        self._valor2 = valor2

    def sumar(self):
        resultado = self._valor1 + self._valor2
        print(f'{resultado}')

    def restar(self):
        resultado = self._valor1 - self._valor2
        print(f'{resultado}')

    def multiplicar(self):
        resultado =  self._valor1 * self._valor2
        print(f'{resultado}')

    def division(self):
        resultado =  self._valor1 / self._valor2
        print(f'{resultado}')

    @property
    def valor1(self):
        return self._valor1
    @valor1.setter
    def valor1(self, valor1):
        self._valor1 = valor1

    @property
    def valor2(self):
        return self._valor2
    @valor2.setter
    def valor2(self, valor2):
        self._valor2 = valor2



if __name__ == '__main__':
    operacion = Arimetica(10,25)
    print('Primer Objeto')
    print(f'Valor1 del objeto operacion: {operacion.valor1}')
    print('Segundo Objeto')
    print(f'Valor2 del objeto operacion: {operacion.valor2}')
    print(f'Suma 10,25:', operacion.sumar())
    print('Resta 10,25:', operacion.restar())
    print('multiplicacion 10,25:', operacion.multiplicar())
    print('division 10,25:', operacion.division())
    print('=======================================')
    operacion._valor1 = 50
    operacion._valor2 = 10
    print(f'Valor1 del objeto operacion: {operacion.valor1}')
    print(f'Valor2 del objeto operacion: {operacion.valor2}')
    print(f'Suma 50,10:', operacion.sumar())
    print('Resta 50,10:', operacion.restar())
    print('multiplicacion 50,10:', operacion.multiplicar())
    print('division 50,10:', operacion.division())