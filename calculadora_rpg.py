#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import random

print("╔════════════════════════════════╗")
print("║  CALCULADORA RPG               ║")
print("╚════════════════════════════════╝")

while True:
    print("\n--- MENU PRINCIPAL ---")
    print("1 - Calcular Dano")
    print("2 - Calcular Cura")
    print("3 - Calcular Experiência")
    print("4 - Calcular Atributo")
    print("5 - Rolagem de Dado")
    print("6 - Sair")

    opcao = input("\nDigite a opção: ")

    if opcao == "6":
        print("\n🎮 Calculadora encerrada. Até a próxima aventura!")
        break

    if opcao not in ["1", "2", "3", "4", "5"]:
        print(" Opção inválida!")
        continue

    # === CALCULAR DANO ===
    if opcao == "1":
        print("\n  CALCULADORA DE DANO")
        try:
            ataque = float(input("Digite o valor do ataque: "))
            defesa = float(input("Digite o valor da defesa do inimigo: "))
            
            dano = ataque - (defesa * 0.5)
            dano = max(1, dano)  # Mínimo de 1 de dano
            
            print(f"\n Dano causado: {dano:.1f} HP")
            if dano > ataque * 0.8:
                print(" GOLPE CRÍTICO!")
        except ValueError:
            print(" Digite números válidos!")

    # === CALCULAR CURA ===
    elif opcao == "2":
        print("\n CALCULADORA DE CURA")
        try:
            poder_cura = float(input("Digite o poder de cura: "))
            modificador = float(input("Digite o modificador (0.5 a 2.0): "))
            
            cura = poder_cura * modificador
            
            print(f"\n✨ HP restaurado: {cura:.1f}")
        except ValueError:
            print(" Digite números válidos!")

    # === CALCULAR EXPERIÊNCIA ===
    elif opcao == "3":
        print("\n CALCULADORA DE EXPERIÊNCIA")
        try:
            nivel_inimigo = float(input("Digite o nível do inimigo: "))
            seu_nivel = float(input("Digite seu nível: "))
            
            exp_base = nivel_inimigo * 100
            
            if seu_nivel >= nivel_inimigo:
                multiplicador = 0.5
            else:
                multiplicador = 1 + (nivel_inimigo - seu_nivel) * 0.2
            
            exp_total = exp_base * multiplicador
            
            print(f"\n XP recebido: {exp_total:.0f}")
        except ValueError:
            print(" Digite números válidos!")

    # === CALCULAR ATRIBUTO ===
    elif opcao == "4":
        print("\n CALCULADORA DE ATRIBUTO")
        try:
            atributo_base = float(input("Digite o atributo base: "))
            bonus = float(input("Digite o bônus: "))
            
            atributo_final = atributo_base + bonus
            
            print(f"\n Atributo final: {atributo_final:.1f}")
        except ValueError:
            print(" Digite números válidos!")

    # === ROLAGEM DE DADO ===
    elif opcao == "5":
        print("\n ROLAGEM DE DADO")
        try:
            lados = int(input("Digite quantos lados tem o dado (ex: 20): "))
            quantidade = int(input("Quantos dados? (ex: 1): "))
            
            if lados <= 0 or quantidade <= 0:
                print(" Valores devem ser maiores que 0!")
                continue
            
            resultados = [random.randint(1, lados) for _ in range(quantidade)]
            total = sum(resultados)
            
            print(f"\n Resultado(s): {resultados}")
            print(f" Total: {total}")
        except ValueError:
            print(" Digite números inteiros válidos!")

print("\nObrigado por usar a Calculadora RPG!")
