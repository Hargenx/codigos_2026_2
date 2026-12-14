def resumir_gastos(arq_entrada, arq_saida):
    categorias = []
    totais = []

    ent = open(arq_entrada, "r", encoding="utf-8")

    for linha in ent:
        partes = linha.strip().split(";")
        cat = partes[0]
        valor = float(partes[1])

        if cat in categorias:
            pos = categorias.index(cat)
            totais[pos] += valor
        else:
            categorias.append(cat)
            totais.append(valor)
    ent.close()

    lista = open(arq_saida, "w", encoding="utf-8")
    
    for i in range(len(categorias)):
        lista.writelines(f"{categorias[i]}: R$ {totais[i]}\n")
    
    lista.close()

resumir_gastos('gastos.txt', 'resumo_gastos2.txt')