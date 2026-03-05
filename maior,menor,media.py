while True:
    try:
        n= int(input("Digite a quantidade de números (n > 0 ):"))
        if n > 0:
            break 
        else:
            print("Por Favor, digite um número inteiro positivo.")
    except ValueError:
        print("Entrada inválida. Digite um número inteiro.")

numeros = []
for i in range(n):
    while True:
        try:
            num=float(input(f"Digite o {i+1}º número: "))
            numeros.append(num)
            break
        except ValueError:
            print("Entrada invalida. Digite um número.")

if len(numeros) > 0:
    maior = max(numeros)
    menor = min(numeros)
    media = sum(numeros) / len(numeros)

    print("-"*20)
    print(f"lista: {numeros}")
    print(f"Maior: {maior}")
    print(f"Menor: {menor}")
    print(f"Média: {media:.2f}")
    print("-" * 20)