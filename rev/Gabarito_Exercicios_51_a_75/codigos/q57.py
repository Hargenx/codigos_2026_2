# Solução da questão 57 - Python 3.11+

def media_ponderada(nota1: float, nota2: float) -> float:
    return (2 * nota1 + 5 * nota2) / 7


def executar() -> None:
    maior_media = None
    for turma in range(1, 4):
        total_turma = 0.0
        aprovados = 0
        print(f"\nTurma {turma}")
        for aluno in range(1, 5):
            n1 = float(input(f"Aluno {aluno}, nota 1: "))
            n2 = float(input(f"Aluno {aluno}, nota 2: "))
            media = media_ponderada(n1, n2)
            print(f"Aluno {aluno}: {media:.2f}")
            total_turma += media
            if media >= 6:
                aprovados += 1
            if maior_media is None or media > maior_media:
                maior_media = media
        print(f"Média da turma: {total_turma / 4:.2f}")
        print(f"Aprovados: {aprovados}")
    print(f"Maior média da instituição: {maior_media:.2f}")


if __name__ == "__main__":
    executar()
