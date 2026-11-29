# Solução da questão 62 - Python 3.11+

def conta_ocorrencias(texto: str, trecho: str) -> int:
    if not trecho:
        return 0
    total = 0
    inicio = 0
    while True:
        posicao = texto.find(trecho, inicio)
        if posicao == -1:
            return total
        total += 1
        inicio = posicao + 1  # Avança um caractere: permite sobreposição.


if __name__ == "__main__":
    print(conta_ocorrencias("banana", "ana"))  # 2
    print(conta_ocorrencias("aaaa", "aa"))  # 3
    print(conta_ocorrencias("abc", ""))  # 0
