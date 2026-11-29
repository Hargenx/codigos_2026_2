# Solução da questão 70 - Python 3.11+

def resumir_vendas(matriz: list[list[float]]) -> tuple[list[float],
                                                         list[float], float, int]:
    if len(matriz) != 4 or any(len(linha) != 3 for linha in matriz):
        raise ValueError("A matriz deve ter 4 linhas e 3 colunas.")
    por_funcionario = [0.0] * 4
    por_dia = [0.0] * 3
    for i, linha in enumerate(matriz):
        for j, valor in enumerate(linha):
            por_funcionario[i] += valor
            por_dia[j] += valor
    total_geral = sum(por_funcionario)
    melhor = por_funcionario.index(max(por_funcionario))
    return por_funcionario, por_dia, total_geral, melhor


if __name__ == "__main__":
    vendas = [[100, 200, 150], [90, 80, 100],
              [250, 100, 200], [200, 200, 100]]
    funcionario, dia, geral, melhor = resumir_vendas(vendas)
    print("Totais por funcionário:", funcionario)
    print("Totais por dia:", dia)
    print("Total geral:", geral, "| Melhor índice:", melhor)
