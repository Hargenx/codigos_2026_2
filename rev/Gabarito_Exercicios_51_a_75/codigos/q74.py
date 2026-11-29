# Solução da questão 74 - Python 3.11+

def estatisticas_pares(lista: list) -> list[int]:
    quantidade = 0
    soma = 0
    for elemento in lista:
        if isinstance(elemento, list):
            qtd_interna, soma_interna = estatisticas_pares(elemento)
            quantidade += qtd_interna
            soma += soma_interna
        elif elemento > 0 and elemento % 2 == 0:
            quantidade += 1
            soma += elemento
    return [quantidade, soma]


if __name__ == "__main__":
    valores = [2, [-4, 6], [3, [8, 0]]]
    print(estatisticas_pares(valores))  # [3, 16]
    print(estatisticas_pares([]))  # [0, 0]
