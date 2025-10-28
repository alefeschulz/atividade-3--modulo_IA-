import math

# 1 - Área da Circunferência
def area_circunferencia():
    print("\n=== Cálculo da Área da Circunferência ===")
    while True:
        try:
            raio = float(input("Digite o valor do raio: "))
            break
        except ValueError:
            print("⚠️ Entrada inválida! Digite um número.")
    pi = 3.14159265
    area = pi * (raio ** 2)
    print(f"A={area:.4f}\n")


# 2 - Classificador de Idade
def classificador_idade():
    print("\n=== Classificador de Idade ===")
    while True:
        try:
            idade = int(input("Digite sua idade: "))
            break
        except ValueError:
            print("⚠️ Entrada inválida! Digite um número inteiro.")
    if idade < 0:
        print("Idade inválida!\n")
    elif idade <= 12:
        print("Categoria: Criança\n")
    elif idade <= 17:
        print("Categoria: Adolescente\n")
    elif idade <= 59:
        print("Categoria: Adulto\n")
    else:
        print("Categoria: Idoso\n")


# 3 - Calculadora de IMC
def calculadora_imc():
    print("\n=== Calculadora de IMC ===")
    while True:
        try:
            peso = float(input("Digite o peso (kg): "))
            altura = float(input("Digite a altura (m): "))
            break
        except ValueError:
            print("⚠️ Entrada inválida! Digite valores numéricos.")
    imc = peso / (altura ** 2)
    if imc < 18.5:
        classificacao = "Abaixo do peso"
    elif imc < 25:
        classificacao = "Peso normal"
    elif imc < 30:
        classificacao = "Sobrepeso"
    else:
        classificacao = "Obeso"
    print(f"IMC = {imc:.2f} → {classificacao}\n")


# 4 - Conversor de Temperatura
def conversor_temperatura():
    print("\n=== Conversor de Temperatura ===")
    unidades = ["C", "F", "K"]
    while True:
        try:
            temp = float(input("Digite a temperatura: "))
            origem = input("Unidade de origem (C/F/K): ").upper()
            destino = input("Converter para (C/F/K): ").upper()
            if origem not in unidades or destino not in unidades:
                print("⚠️ Unidade inválida! Use apenas C, F ou K.")
                continue
            break
        except ValueError:
            print("⚠️ Entrada inválida! Digite um número válido.")

    # Converter origem para Celsius
    if origem == "F":
        temp_c = (temp - 32) * 5/9
    elif origem == "K":
        temp_c = temp - 273.15
    else:
        temp_c = temp

    # Converter Celsius para destino
    if destino == "F":
        resultado = temp_c * 9/5 + 32
    elif destino == "K":
        resultado = temp_c + 273.15
    else:
        resultado = temp_c

    print(f"{temp:.2f}°{origem} = {resultado:.2f}°{destino}\n")


# 5 - Verificador de Ano Bissexto
def verificador_bissexto():
    print("\n=== Verificador de Ano Bissexto ===")
    while True:
        try:
            ano = int(input("Digite o ano: "))
            break
        except ValueError:
            print("⚠️ Entrada inválida! Digite um número inteiro.")
    if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
        print(f"{ano} é um ano bissexto.\n")
    else:
        print(f"{ano} não é um ano bissexto.\n")


# 6 - Calculadora de Comissão
def calculadora_comissao():
    print("\n=== Calculadora de Comissão ===")
    nome = input("Digite o nome do vendedor: ")
    while True:
        try:
            salario_fixo = float(input("Digite o salário fixo (R$): "))
            vendas = float(input("Digite o total de vendas (R$): "))
            break
        except ValueError:
            print("⚠️ Entrada inválida! Digite valores numéricos.")
    total = salario_fixo + (vendas * 0.15)
    print(f"TOTAL = R$ {total:.2f}\n")


# 7 - Calculadora da Média
def calculadora_media():
    print("\n=== Calculadora da Média ===")
    notas = []
    pesos = [2, 3, 4, 1]

    for i in range(4):
        while True:
            try:
                nota = float(input(f"Digite a nota N{i+1}: "))
                notas.append(nota)
                break
            except ValueError:
                print("⚠️ Entrada inválida! Digite um número válido.")

    media = (notas[0]*2 + notas[1]*3 + notas[2]*4 + notas[3]*1) / 10
    print(f"Media: {media:.1f}")

    if media >= 7.0:
        print("Aluno aprovado.\n")
    elif media < 5.0:
        print("Aluno reprovado.\n")
    else:
        print("Aluno em exame.")
        while True:
            try:
                exame = float(input("Nota do exame: "))
                break
            except ValueError:
                print("⚠️ Entrada inválida! Digite um número válido.")
        print(f"Nota do exame: {exame:.1f}")
        media_final = (media + exame) / 2
        if media_final >= 5.0:
            print("Aluno aprovado.")
        else:
            print("Aluno reprovado.")
        print(f"Media final: {media_final:.1f}\n")


# ======= MENU PRINCIPAL =======
while True:
    print("===== MENU DE OPÇÕES =====")
    print("1 - Área da Circunferência")
    print("2 - Classificador de Idade")
    print("3 - Calculadora de IMC")
    print("4 - Conversor de Temperatura")
    print("5 - Verificador de Ano Bissexto")
    print("6 - Calculadora de Comissão")
    print("7 - Calculadora da Média")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        area_circunferencia()
    elif opcao == "2":
        classificador_idade()
    elif opcao == "3":
        calculadora_imc()
    elif opcao == "4":
        conversor_temperatura()
    elif opcao == "5":
        verificador_bissexto()
    elif opcao == "6":
        calculadora_comissao()
    elif opcao == "7":
        calculadora_media()
    elif opcao == "0":
        print("\nSaindo do programa... Até mais! 👋")
        break
    else:
        print("\n⚠️ Opção inválida! Escolha um número entre 0 e 7.\n")
