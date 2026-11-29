# Solução da questão 75 - Python 3.11+

from pathlib import Path


def processar_notas(entrada: str | Path = "notas.txt",
                   saida: str | Path = "resultado.txt") -> tuple[int, int, float | None]:
    total_alunos = 0
    aprovados = 0
    soma_medias = 0.0
    with (
        open(entrada, "r", encoding="utf-8") as origem,
        open(saida, "w", encoding="utf-8") as destino,
    ):
        for linha in origem:
            if not linha.strip():
                continue
            nome, texto_n1, texto_n2 = linha.strip().split(",")
            media = (float(texto_n1) + float(texto_n2)) / 2
            situacao = "Aprovado" if media >= 6 else "Reprovado"
            destino.write(f"{nome},{media:.1f},{situacao}\n")
            total_alunos += 1
            if media >= 6:
                aprovados += 1
            soma_medias += media
    geral = soma_medias / total_alunos if total_alunos else None
    return total_alunos, aprovados, geral


def executar() -> None:
    total, aprovados, geral = processar_notas()
    print("Alunos:", total, "| Aprovados:", aprovados)
    if geral is None:
        print("Não há média geral a calcular.")
    else:
        print(f"Média geral: {geral:.2f}")
    print("Resultado gravado em resultado.txt")


if __name__ == "__main__":
    executar()
