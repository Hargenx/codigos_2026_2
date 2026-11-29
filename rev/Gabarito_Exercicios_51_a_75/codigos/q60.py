# Solução da questão 60 - Python 3.11+

def selecionar_numeros(n: int) -> list[int]:
    """Seleciona múltiplos de 3 ou 5, mas não de ambos."""
    return [numero for numero in range(1, n + 1)
            if (numero % 3 == 0) != (numero % 5 == 0)]


if __name__ == "__main__":
    numeros = selecionar_numeros(20)
    print(numeros)
    print("Quantidade:", len(numeros))
