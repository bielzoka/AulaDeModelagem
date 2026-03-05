frase = input("Digite uma frase: ").lower()
vogais = "aeiou"

total_vogais = 0 
contagem_individual = {'a': 0, 'e': 0, 'i': 0, 'o': 0, 'u': 0}

for char in frase:
    if char in vogais:
        total_vogais += 1 
        contagem_individual[char] += 1

print(f"\ntotal de vogais: {total_vogais}")
print("contagem por vogal: ")
for vogal, contagem in contagem_individual.items():
    print(f"{vogal}: {contagem}")