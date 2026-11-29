# Solução da questão 68 - Python 3.11+

def frequencias(numeros: list[int]) -> list[list[int]]:
    vistos = []
    resultado = []
    for numero in numeros:
        if numero not in vistos:
            vistos.append(numero)
            resultado.append([numero, numeros.count(numero)])
    return resultado


if __name__ == "__main__":
    print(frequencias([3, 2, 3, 5, 2, 3]))
