# Solução da questão 69 - Python 3.11+

def diferenca(a: list[int], b: list[int]) -> list[int]:
    resultado = []
    for numero in a:
        if numero not in b and numero not in resultado:
            resultado.append(numero)
    return resultado


if __name__ == "__main__":
    a = [5, 2, 5, 8, 3, 2]
    b = [2, 9]
    print(diferenca(a, b))  # [5, 8, 3]
    print("a:", a, "b:", b)
