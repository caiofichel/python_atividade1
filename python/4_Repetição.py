# -*- coding: utf-8 -*-

# Programa: Multiplicador interativo
import os

while True:
    # Solicita os dois números ao usuário
    os.system("cls")
    numero1 = float(input("Digite o primeiro número: "))
    numero2 = float(input("Digite o segundo número: "))

    # Calcula a Multiplicação 
    resultado = numero1 * numero2

    # Exibe o resultado
    print(f"\nO resultado da multiplicação de {numero1} x {numero2} é = {resultado}\n")

    # Pergunta se o usuário deseja continuar
    continuar = input("Deseja fazer outro cálculo? (s/n): ") .strip().lower()

    # Se o usuário digitar 'n', o programa encerra
    if continuar != 's':
        print("\nPrograma encerrado. Até logo!")
        break

print("-" * 40) # separador visual