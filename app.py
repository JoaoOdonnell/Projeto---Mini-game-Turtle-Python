from turtle import Turtle

turtle = Turtle()

# # Definir velocidade
# turtle.speed(1)
# # Mover para frente
# turtle.forward(100)
# # Rotacionar em X graus para direita
# turtle.right(90)
# turtle.forward(100)
# # Rotacionar em X graus para esquerda
# turtle.left(90)
# turtle.forward(100)
# # Movimentar para trás
# turtle.backward(200)

# fazer o jogo:


def foward(valor):
    turtle.forward(valor)


def right(valor):
    turtle.right(valor)


def left(valor):
    turtle.left(valor)


def backward(valor):
    turtle.backward(valor)


def reset():
    turtle.reset()


def exit(): 
    turtle.bye()


turtle.speed(1)


while True:

    print("-" * 20)
    print("MINI-GAME TURTLE".center(20))
    print("-" * 20)

    print("1 - Andar para frente")
    print("2 - Andar para trás")
    print("3 - Rotacionar para esquerda")
    print("4 - Rotacionar para direita")
    print("5 - Resetar")
    print("0 - Sair")

    while True:
        try:
            opcao = int(input("Escolha uma opção: "))
            break
        except ValueError:
            print("Opção inválida!")

    while True:
        try:
            if opcao == 1:
                distancia = int(
                    input("Qual a distância que você deseja percorrer? "))
                foward(distancia)
                break
            elif opcao == 2:
                distancia = int(
                    input("Qual a distância que você deseja percorrer? "))
                backward(distancia)
                break
            elif opcao == 3:
                angulo = int(
                    input("Qual o angulo que você deseja rotacionar? "))
                left(angulo)
                break
            elif opcao == 4:
                angulo = int(
                    input("Qual o angulo que você deseja rotacionar? "))
                right(angulo)
                break
            elif opcao == 5:
                reset()
            elif opcao == 0:
                exit()
                break
        except ValueError:
            print("Digite um valor válido.!")

    while True:
        opcao = input("Deseja continuar? [S/N] ").upper()
        if opcao == "S":
            break
        else:
            if opcao == "N":
                print("Jogo encerrado.")
                exit()
