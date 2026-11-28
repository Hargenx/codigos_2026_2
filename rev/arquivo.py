def calcular_media(nota1: float, nota2: float) -> float:
    """
    Calcula a média de duas notas.
    """
    return (nota1 + nota2) / 2
    
def ler_nota(msg: str) -> float:
    """
    Lê uma nota do usuário, garantindo que seja um número válido.
    """
    nota = float(input(msg))
    while nota < 0 or nota > 10:
        print("Nota inválida. Digite uma nota entre 0 e 10.")
        nota = float(input(msg))
    return nota

if __name__ == "__main__":
    alunos = []
    while True:
        nome = input("Digite o nome do aluno (Digite FIM para encerrar): ").strip()
        if nome.upper() == "FIM":
            break
        if nome == "":
            print("Nome inválido. Digite um nome válido.")
            continue
        nota1 = ler_nota("Digite a primeira nota: ")
        nota2 = ler_nota("Digite a segunda nota: ")
        alunos.append([nome, nota1, nota2])
        linhas = []
        for nome, nota1, nota2 in alunos:
            media = calcular_media(nota1, nota2)
            situacao = "Aprovado" if media >= 6 else "Reprovado"
            linha = f"{nome}: {media:.2f} | {situacao}"
            linhas.append(linha)

        with open("relatorio.txt", "w", encoding="utf-8") as arquivo:
            arquivo.write("RELATORIO DE NOTAS\n")
            arquivo.write("--------------------------------\n")
            for linha in linhas:
                arquivo.write(linha + "\n")
            arquivo.write("--------------------------------\n")
            arquivo.write(f"Total de alunos: {len(alunos)}\n")

        print("Relatório gerado com sucesso! Verifique o arquivo 'relatorio.txt'.")

        with open("relatorio.txt", "r", encoding="utf-8") as arquivo:
            print(arquivo.read())