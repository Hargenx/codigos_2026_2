# Solução da questão 59 - Python 3.11+

def imprimir_padrao() -> None:
    i = 1
    while i <= 3:
        j = 1
        while j <= i:
            print(i * j, end=" ")
            j += 1
        print()
        i += 1


if __name__ == "__main__":
    imprimir_padrao()

# Saída exata (há espaço ao final de cada linha):
# 1 
# 2 4 
# 3 6 9 
# O laço interno executa 1, 2 e 3 vezes, respectivamente.
