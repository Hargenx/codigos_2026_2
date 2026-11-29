# Solução da questão 64 - Python 3.11+

def reorganizar(texto: str) -> str:
    if "-" not in texto:
        return texto
    posicao = texto.find("-")
    antes, depois = texto[:posicao], texto[posicao + 1:]
    if not antes or not depois or "-" in depois:
        return texto
    return f"{depois}&{antes}"


if __name__ == "__main__":
    for texto in ["casa-verde", "-casa", "casa-", "a-b-c", "sem"]:
        print(texto, "->", reorganizar(texto))
