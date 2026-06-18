nome = str(input("Digite seu nome: "))
nota1 = float(input("Digite sua primeira nota: "))
nota2 = float(input("Digite sua segunda nota: "))

media = (nota1 + nota2) / 2
mediapond = ((nota1 * 6) + (nota2 * 5)) / 11

while True:
    opcao = int(input("Opção 1 - Média aritmética\nOpção 2 - Média ponderada\nOpção: "))
    if opcao == 1:
        print(f"A média aritmética do aluno {nome} é {media}")
        break
    elif opcao == 2:
        print(f"A média ponderada do aluno {nome} é {mediapond:.2f}")
        break
    else:
        print("Opção inválida.")
        continue