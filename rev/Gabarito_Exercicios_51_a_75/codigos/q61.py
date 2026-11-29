# Solução da questão 61 - Python 3.11+

def ultima_posicao(texto: str, caractere: str) -> int:
    posicao = -1
    for indice, atual in enumerate(texto):
        if atual == caractere:
            posicao = indice
    return posicao


if __name__ == "__main__":
    for frase, letra in [("banana", "a"), ("banana", "z"), ("", "a")]:
        print(frase, letra, "->", ultima_posicao(frase, letra))
