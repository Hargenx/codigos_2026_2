# Solução da questão 56 - Python 3.11+

def ler_nota() -> float:
    while True:
        try:
            nota = float(input("Nota (0 a 10): "))
        except ValueError:
            print("Digite um número válido.")
            continue
        if 0 <= nota <= 10:
            return nota
        print("A nota deve estar entre 0 e 10.")


def estatisticas_notas(notas: list[float]) -> tuple[float, float, float, int]:
    if not notas:
        raise ValueError("A lista não pode estar vazia.")
    total = 0.0
    maior = menor = notas[0]
    abaixo = 0
    for nota in notas:
        total += nota
        maior = max(maior, nota)
        menor = min(menor, nota)
        if nota < 6:
            abaixo += 1
    return total / len(notas), maior, menor, abaixo


def executar() -> None:
    notas = [ler_nota() for _ in range(6)]
    media, maior, menor, abaixo = estatisticas_notas(notas)
    print(f"Média: {media:.2f}; maior: {maior}; menor: {menor}")
    print(f"Abaixo de 6: {abaixo}")


if __name__ == "__main__":
    executar()
