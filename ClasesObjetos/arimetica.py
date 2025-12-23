class Arimetica:
    def __init__(self,valor1,valor2):
        self.valor1 = valor1
        self.valor2 = valor2

    def sumar(self):
        return self.valor1 + self.valor2

    def restar(self):
        return  self.valor1 - self.valor2

    def multiplicar(self):
        return  self.valor1 * self.valor2

    def division(self):
        return  self.valor1 / self.valor2

if __name__ == '__main__':
    operacion = Arimetica(10,25)
    print(f'Suma 10,25:', operacion.sumar())
    print('Resta 10,25:', operacion.restar())
    print('multiplicacion 10,25:', operacion.multiplicar())
    print('division 10,25:', operacion.division())
