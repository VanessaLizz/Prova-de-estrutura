número = 7
tentativa = 0

while tentativa < 3:
    chute = int(input("Digite um número: "))
    tentativa += 1
    if chute == número:
        print(f"Você acertou o número")
        break

else: print(f"Você não conseguiu acertar. Tente novamente!!")