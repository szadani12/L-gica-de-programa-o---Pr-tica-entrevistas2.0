import math
from fractions import Fraction

# 1 - Par ou Ímpar
def Par_ou_impar():
    numero = int(input("Digite um número para verificar se ele é ímpar ou par: "))
    if numero % 2 == 0:
        print("O número é par.")
    else:
        print("O numero é ímpar.")


# 2 - FizzBuzz 
def Fizzbuzz():
    for numero in range(1,101):
        if numero % 3 == 0 and numero % 5 == 0:
            print("FizzBuzz")
        elif numero % 3 == 0:
            print("Fizz")
        elif numero % 5 == 0:
            print("Buzz")
        else:
            print(numero)


# 3 - Fatorial
def Fatorial():
    numero = int(input("Diigite um número: "))
    fatorial = 1
    for i in range(1, numero + 1):
        fatorial *= i
    print(f"{numero}! = {fatorial}.")


# 3 - Fatorial só que com math
def Fatorial_2():
    N = int(input("Diigite um número: "))
    print (math.factorial(N))


# 4 - Sequência de Fibonacci Fn = Fn-1 + Fn-2
def Fibonacci():
    n = int(input("Digite um número máximo para a sequência Fibonacci: "))
    a, b = 0, 1
    lista = []
    for _ in range(n):
        lista.append(a)
        a, b = b, a + b
        print(lista) 
 

# 5 - Verificador de Número Primo
def Numero_primo():
    numero = int(input("Digite um número: "))
    divisores = 0 
    for i in range(1, numero + 1):
        if numero % i == 0:
            divisores = divisores + 1
    if divisores == 2:
        print("É primo.")
    else:
        print("Não é primo")


# 5 - Verificador de Número Primo diferente
def Numero_primo_2():
    n = int(input("Qual número você quer verificar se é primo?: "))
    if n > 1:
        primo = True
        for i in range(2,n):
                if n % i == 0:
                    primo = False
                    break
    else:
        primo = False
    if primo:
        print(f"{n} é primo.")
    else:
        print(f"{n} não é primo")


# 6 - Soma dos Dígitos
def Soma():
    numero = input("Digite um número: ")
    soma = 0
    for digito in numero:
        soma += int(digito)
    print(f" A soma dos dígitos é = {soma}.")


def Soma_2():
    n = int(input("Digite um número: "))
    soma = 0
    if n == 0:
        soma = 0
    else:
        while n > 0:
            soma += n % 10
            n //= 10
    print(soma)




# 7 - Ano Bissexto 
def Ano_bissexto():
    ano = int(input("Digite um ano para descobrir se é bissexto: "))
    if ano % 100 == 0 and ano % 400 == 0:
        print(f"{ano} é bissexto.")
    elif ano % 4 == 0 and ano % 100 != 0:
        print(f"{ano} é bissexto.")
    else:
        print(f"{ano} não é bissexto.")


# 8 - Conversor de Temperatura
def Temperatura():
    farenheit = int(input("Digite uma temperatura em farenheit: "))
    resultado = farenheit - 32
    celsius = resultado * 0.55
    print(f"{farenheit}°F convertido para Celsius é {celsius}°C")


# 9 - Inversor de Palavras
# 10 - Verificador de Palíndromo
# 11 - Contador de Vogais e Consoantes
# 12 - Anagramas

Soma_2()