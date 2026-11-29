# Solução da questão 65 - Python 3.11+

def proxima_letra(c: str) -> str:
    if len(c) != 1 or not "A" <= c <= "Z":
        return c
    deslocamento = (ord(c) - ord("A") + 1) % 26
    return chr(ord("A") + deslocamento)


def transformar_frase(frase: str) -> str:
    return "".join(proxima_letra(caractere) for caractere in frase)


if __name__ == "__main__":
    print(proxima_letra("Z"))  # A
    print(transformar_frase("ABC XYZ! abc 123"))
