import random

numero_secreto = random.randint(1,10)
tentativas = 0
acertou = False

print("Jogo de adivinhação")
print("Tente adivinhar entre 1 e 10")

while not acertou:
    palpite = int(input("Digite um número entre 1 a 10: "))
    tentativas += 1

    if palpite == numero_secreto:
        print(f"Você acertou em {tentativas} tentativas!")
        acertou = True

    elif palpite < numero_secreto:
        print("Número maior!")
    else:
        print("Numero menor!")
