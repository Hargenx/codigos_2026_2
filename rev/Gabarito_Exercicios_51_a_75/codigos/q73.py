# Solução da questão 73 - Python 3.11+

def remover_caractere(texto: str, c: str) -> str:
    if len(c) != 1:
        raise ValueError("Informe um único caractere.")
    if not texto:  # Caso base.
        return ""
    primeiro = "" if texto[0] == c else texto[0]
    return primeiro + remover_caractere(texto[1:], c)


if __name__ == "__main__":
    print(remover_caractere("banana", "a"))  # bnn
    print(remover_caractere("casa", "z"))  # casa
    print(remover_caractere("", "a"))  # string vazia
