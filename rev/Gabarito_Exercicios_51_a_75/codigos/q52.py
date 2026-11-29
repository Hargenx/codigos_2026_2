# Solução da questão 52 - Python 3.11+

def pode_inscrever(idade: int, autorizado: bool, vagas: int) -> bool:
    """Verifica disponibilidade e requisito de idade/autorização."""
    return vagas > 0 and (idade >= 18 or (16 <= idade < 18 and autorizado))


if __name__ == "__main__":
    for caso in [(15, True, 2), (16, True, 2), (17, False, 2),
                 (18, False, 1), (18, True, 0)]:
        print(caso, "->", pode_inscrever(*caso))
