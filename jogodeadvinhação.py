import random

# O programa escolhe um número aleatório
numero_secreto = random.randint(1, 1000)
tentativas = 0
acertou = False

print("--- Jogo de Adivinhação ---")
print("Tente adivinhar o número entre 1 e 1000.")

while not acertou:
    palpite = int(input("Qual o seu palpite? "))
    tentativas += 1
    
    if palpite == numero_secreto:
        print(f"Parabéns! Você acertou em {tentativas} tentativas.")
        acertou = True
    elif palpite < numero_secreto:
        print("Dica: O número é MAIOR.")
    else:
        print("Dica: O número é MENOR.")