numero = int(input("Digite o numero: "))
limite = int(input("Até qual numero deseja multiplicar?" ))

print(f"\n Tabuada do {numero} de 1 a {limite}:")

for i in range (1, limite + 1):
    resultado = numero * i 
    print(f"{numero} x {i} = {resultado}" )