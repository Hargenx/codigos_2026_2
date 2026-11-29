# Solução da questão 66 - Python 3.11+

def posicoes_acima(valores: list[int], limite: int) -> list[list[int]]:
    return [[indice, valor] for indice, valor in enumerate(valores)
            if valor > limite]


if __name__ == "__main__":
    valores = [4, 9, 5, 10]
    print(posicoes_acima(valores, 5))  # [[1, 9], [3, 10]]
    print("Original:", valores)
