import random

print("Bem vindo ao jogo de acerto\nNeste jogo teremos valores de 0 a 20 e você deve acertar")
i = int(0)
A = random.randint(     1,  20)
Incorreto = str("Resposta incorreta, tenta denovo")
while True:
    resposta = int(input("Insira o número:"))

    if resposta == A:
        print(f"Você conseguiu, a resposta é {A}\nTentativas: {i}")
        break
    else:
        i+=1
        print(Incorreto + "\n" + f"Tentativa: {i}")
