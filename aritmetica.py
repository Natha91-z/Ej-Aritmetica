class Aritmetica:
    def __init__(self, operando1, operando2):
        self.operando1 = operando1
        self.operando2 = operando2
        
    def suma(self):
        resultado = self.operando1 + self.operando2
        print(f'La suma de {resultado}')
        
    def resta(self):
        resultado = self.operando1 - self.operando2
        print(f'La resta de {resultado}')
        
    def multiplicacion(self):
        resultado = self.operando1 * self.operando2
        print(f'La multiplicacion de {resultado}')
        
    def division(self):
        resultado = self.operando1 / self.operando2
        print(f'La division de {resultado}')
        
#programa principal
if __name__ == '__main__':
    print('*** Ej Aritmetica ***')
    aritmetica1 = Aritmetica(10, 5)
    aritmetica1.suma()
    aritmetica1.resta()
    
#Segundo Objeto
    aritmetica2 = Aritmetica(20, 4)
    print()
    aritmetica2.suma()
    aritmetica2.resta()