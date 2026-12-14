def buscar_categoria(grupos: list,categoria: str) -> int:
    for indice, grupo in enumerate(grupos):
        if grupo[0] == categoria:
            return indice
    return -1  # Categoria não encontrada

def resumir_gastos(arq_entrada: str, arq_saida: str) -> None:
    grupos = []

    # Lê os gastos e agrupar por categoria
    with open(arq_entrada, 'r', encoding='utf-8') as arquivo:
        for linha in arquivo:
            # Processa cada linha do arquivo
            linha = linha.strip()

            if not linha:
                continue  # Ignora linhas vazias

            categoria, valor = linha.split(';')
            categoria = categoria.strip()
            valor = float(valor.strip())

            posicao = buscar_categoria(grupos, categoria)

            if posicao == -1:
                # Categoria não encontrada, adiciona nova categoria
                grupos.append([categoria, valor]) 
            else:
                grupos[posicao][1] += valor  # Atualiza o valor existente

    with open(arq_saida, 'w', encoding='utf-8') as arquivo_saida:
        for categoria, total in grupos:
            arquivo_saida.write(f"{categoria}: R${total:.2f}\n")

if __name__ == "__main__":
    resumir_gastos('gastos.txt', 'resumo_gastos.txt')