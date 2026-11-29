# Gabarito comentado — Exercícios 51 a 75

Soluções independentes em Python 3.11+. Cada questão está organizada em funções; nas questões 58 e 67, uma classe agrupa operações sobre o mesmo estado.

## Questão 51

**Comentário:** A função separa o cálculo da interação com o teclado. O desconto é determinado pela quantidade e a validação impede valores não positivos.

```python
def calcular_compra(quantidade: int, preco: float) -> tuple[float, float, float]:
    """Retorna (subtotal, desconto, total) da compra."""
    if quantidade <= 0 or preco <= 0:
        raise ValueError("Quantidade e preço devem ser positivos.")
    if quantidade >= 10:
        taxa = 0.10
    elif quantidade >= 5:
        taxa = 0.05
    else:
        taxa = 0.0
    subtotal = quantidade * preco
    desconto = subtotal * taxa
    return subtotal, desconto, subtotal - desconto


def executar() -> None:
    try:
        quantidade = int(input("Quantidade: "))
        preco = float(input("Preço unitário: "))
        subtotal, desconto, total = calcular_compra(quantidade, preco)
    except ValueError as erro:
        print(f"Entrada inválida: {erro}")
        return
    print(f"Subtotal: R$ {subtotal:.2f}")
    print(f"Desconto: R$ {desconto:.2f}")
    print(f"Total: R$ {total:.2f}")


if __name__ == "__main__":
    executar()
```

## Questão 52

**Comentário:** A expressão é uma função booleana: só aprova com vaga disponível e idade suficiente ou autorização válida para 16 e 17 anos.

```python
def pode_inscrever(idade: int, autorizado: bool, vagas: int) -> bool:
    """Verifica disponibilidade e requisito de idade/autorização."""
    return vagas > 0 and (idade >= 18 or (16 <= idade < 18 and autorizado))


if __name__ == "__main__":
    for caso in [(15, True, 2), (16, True, 2), (17, False, 2),
                 (18, False, 1), (18, True, 0)]:
        print(caso, "->", pode_inscrever(*caso))
```

## Questão 53

**Comentário:** Primeiro valida os lados, depois classifica. A checagem de igualdade vem após a validação do triângulo.

```python
def triangulo_valido(a: float, b: float, c: float) -> bool:
    """Testa positividade e desigualdades triangulares."""
    return (min(a, b, c) > 0 and a + b > c
            and a + c > b and b + c > a)


def classificar_triangulo(a: float, b: float, c: float) -> str:
    if not triangulo_valido(a, b, c):
        return "inválido"
    if a == b == c:
        return "equilátero"
    if a == b or a == c or b == c:
        return "isósceles"
    return "escaleno"


if __name__ == "__main__":
    for lados in [(3, 3, 3), (3, 3, 5), (3, 4, 5), (1, 2, 3)]:
        print(lados, "->", classificar_triangulo(*lados))
```

## Questão 54

**Comentário:** O ano é bissexto se divisível por 400 ou divisível por 4 sem ser divisível por 100. O intervalo inclui os extremos.

```python
def eh_bissexto(ano: int) -> bool:
    return ano % 400 == 0 or (ano % 4 == 0 and ano % 100 != 0)


def anos_bissextos(inicio: int, fim: int) -> list[int]:
    if inicio > fim:
        raise ValueError("O ano inicial não pode superar o final.")
    return [ano for ano in range(inicio, fim + 1) if eh_bissexto(ano)]


def executar() -> None:
    try:
        inicio = int(input("Ano inicial: "))
        fim = int(input("Ano final: "))
        anos = anos_bissextos(inicio, fim)
    except ValueError as erro:
        print(f"Entrada inválida: {erro}")
        return
    print("Anos:", anos)
    print("Quantidade:", len(anos))


if __name__ == "__main__":
    executar()
```

## Questão 55

**Comentário:** Compara o valor absoluto da diferença com a tolerância estrita de R$ 0,01; não testa igualdade exata entre floats.

```python
def conferir_pagamento(cobrado: float, pago: float) -> tuple[str, float]:
    """Retorna (situação, diferença absoluta)."""
    diferenca = pago - cobrado
    if abs(diferenca) < 0.01:
        return "Quitado", abs(diferenca)
    if diferenca < 0:
        return "Valor a receber", abs(diferenca)
    return "Valor pago a mais", diferenca


def executar() -> None:
    cobrado = float(input("Valor cobrado: "))
    pago = float(input("Valor pago: "))
    situacao, diferenca = conferir_pagamento(cobrado, pago)
    print(situacao)
    if situacao != "Quitado":
        print(f"Diferença: R$ {diferenca:.2f}")


if __name__ == "__main__":
    executar()
```

## Questão 56

**Comentário:** O laço de leitura valida cada nota. Média, maior, menor e contagem são calculados manualmente, sem sum, max ou min.

```python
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
        if nota > maior:
            maior = nota
        if nota < menor:
            menor = nota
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
```

## Questão 57

**Comentário:** Dois laços aninhados percorrem as 3 turmas e os 4 alunos. A função reaproveita o cálculo ponderado e uma variável controla o maior resultado global.

```python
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
```

## Questão 58

**Comentário:** Uma classe guarda o estado (saldo) e expõe operações seguras. O menu apenas recebe comandos e lida com erros; o cálculo fica nos métodos.

```python
from dataclasses import dataclass


@dataclass
class CaixaEletronico:
    saldo: float = 100.0

    def depositar(self, valor: float) -> None:
        if valor <= 0:
            raise ValueError("O depósito deve ser positivo.")
        self.saldo += valor

    def sacar(self, valor: float) -> None:
        if valor <= 0:
            raise ValueError("O saque deve ser positivo.")
        if valor > self.saldo:
            raise ValueError("Saldo insuficiente.")
        self.saldo -= valor


def executar() -> None:
    caixa = CaixaEletronico()
    while True:
        print("\n1 - Depositar | 2 - Sacar | 3 - Saldo | 0 - Sair")
        opcao = input("Opção: ").strip()
        if opcao == "0":
            break
        if opcao == "3":
            print(f"Saldo: R$ {caixa.saldo:.2f}")
        elif opcao in ("1", "2"):
            try:
                valor = float(input("Valor: "))
                if opcao == "1":
                    caixa.depositar(valor)
                else:
                    caixa.sacar(valor)
            except ValueError as erro:
                print(f"Operação negada: {erro}")
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    executar()
```

## Questão 59

**Comentário:** A cada nova iteração externa, j recomeça em 1. Por isso a quantidade de iterações internas cresce de 1 a 3; o print(end=" ") deixa espaços finais.

```python
def imprimir_padrao() -> None:
    i = 1
    while i <= 3:
        j = 1
        while j <= i:
            print(i * j, end=" ")
            j += 1
        print()
        i += 1


if __name__ == "__main__":
    imprimir_padrao()

# Saída exata (há espaço ao final de cada linha):
# 1 
# 2 4 
# 3 6 9 
# O laço interno executa 1, 2 e 3 vezes, respectivamente.
```

## Questão 60

**Comentário:** A comparação != entre dois resultados booleanos implementa o OU exclusivo: exatamente um dos testes de divisibilidade deve ser verdadeiro.

```python
def selecionar_numeros(n: int) -> list[int]:
    """Seleciona múltiplos de 3 ou 5, mas não de ambos."""
    return [numero for numero in range(1, n + 1)
            if (numero % 3 == 0) != (numero % 5 == 0)]


if __name__ == "__main__":
    numeros = selecionar_numeros(20)
    print(numeros)
    print("Quantidade:", len(numeros))
```

## Questão 61

**Comentário:** Percorre todos os índices com enumerate e guarda o índice da ocorrência mais recente. O valor inicial -1 resolve o caso de ausência.

```python
def ultima_posicao(texto: str, caractere: str) -> int:
    posicao = -1
    for indice, atual in enumerate(texto):
        if atual == caractere:
            posicao = indice
    return posicao


if __name__ == "__main__":
    for frase, letra in [("banana", "a"), ("banana", "z"), ("", "a")]:
        print(frase, letra, "->", ultima_posicao(frase, letra))
```

## Questão 62

**Comentário:** Como a nova busca começa uma posição depois do início da ocorrência anterior, não se perdem sobreposições (como aa em aaaa).

```python
def conta_ocorrencias(texto: str, trecho: str) -> int:
    if not trecho:
        return 0
    total = 0
    inicio = 0
    while True:
        posicao = texto.find(trecho, inicio)
        if posicao == -1:
            return total
        total += 1
        inicio = posicao + 1  # Avança um caractere: permite sobreposição.


if __name__ == "__main__":
    print(conta_ocorrencias("banana", "ana"))  # 2
    print(conta_ocorrencias("aaaa", "aa"))  # 3
    print(conta_ocorrencias("abc", ""))  # 0
```

## Questão 63

**Comentário:** O curto-circuito do and garante que os índices só sejam consultados quando o comprimento for 8. all valida cada posição.

```python
def codigo_valido(codigo: str) -> bool:
    return (len(codigo) == 8
            and all("A" <= letra <= "Z" for letra in codigo[:3])
            and codigo[3] == "-"
            and all("0" <= digito <= "9" for digito in codigo[4:]))


if __name__ == "__main__":
    codigos = ["ABC-1234", "AbC-1234", "ABC1234", "ABC-12A4"]
    for codigo in codigos:
        print(codigo, "->", codigo_valido(codigo))
```

## Questão 64

**Comentário:** A função identifica o primeiro hífen, fatia as duas partes e verifica se não há outro hífen ou partes vazias, sem recorrer a split.

```python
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
```

## Questão 65

**Comentário:** ord/chr permitem avançar um ponto de código nas letras A-Z. O módulo 26 faz Z voltar a A e join recompõe a frase.

```python
def proxima_letra(c: str) -> str:
    if len(c) != 1 or not "A" <= c <= "Z":
        return c
    deslocamento = (ord(c) - ord("A") + 1) % 26
    return chr(ord("A") + deslocamento)


def transformar_frase(frase: str) -> str:
    return "".join(proxima_letra(caractere) for caractere in frase)


if __name__ == "__main__":
    print(proxima_letra("Z"))  # A
    print(transformar_frase("ABC XYZ! abc 123"))
```

## Questão 66

**Comentário:** A compreensão de lista cria um novo resultado, e enumerate entrega índice e valor ao mesmo tempo sem alterar a lista recebida.

```python
def posicoes_acima(valores: list[int], limite: int) -> list[list[int]]:
    return [[indice, valor] for indice, valor in enumerate(valores)
            if valor > limite]


if __name__ == "__main__":
    valores = [4, 9, 5, 10]
    print(posicoes_acima(valores, 5))  # [[1, 9], [3, 10]]
    print("Original:", valores)
```

## Questão 67

**Comentário:** A classe encapsula uma fila simples com lista. append adiciona ao fim, insert(0) dá prioridade e pop(0) atende o primeiro. Para grandes filas, deque seria mais eficiente, mas está fora do material.

```python
from dataclasses import dataclass, field


@dataclass
class Recepcao:
    espera: list[str] = field(default_factory=list)

    def adicionar(self, nome: str) -> None:
        nome = nome.strip()
        if not nome:
            raise ValueError("Informe um nome não vazio.")
        self.espera.append(nome)

    def urgente(self, nome: str) -> None:
        nome = nome.strip()
        if not nome:
            raise ValueError("Informe um nome não vazio.")
        self.espera.insert(0, nome)

    def atender(self) -> str:
        if not self.espera:
            raise IndexError("Não há pessoas aguardando.")
        return self.espera.pop(0)

    def consultar(self) -> list[str]:
        return self.espera.copy()


def executar() -> None:
    recepcao = Recepcao()
    while True:
        print("\n1 - Adicionar | 2 - Urgente | 3 - Atender")
        print("4 - Consultar | 0 - Sair")
        opcao = input("Opção: ").strip()
        if opcao == "0":
            break
        try:
            if opcao == "1":
                recepcao.adicionar(input("Nome: "))
            elif opcao == "2":
                recepcao.urgente(input("Nome: "))
            elif opcao == "3":
                print("Atendido:", recepcao.atender())
            elif opcao == "4":
                print("Espera:", recepcao.consultar())
            else:
                print("Opção inválida.")
        except (ValueError, IndexError) as erro:
            print(erro)


if __name__ == "__main__":
    executar()
```

## Questão 68

**Comentário:** As listas vistos e resultado mantêm a ordem de primeira aparição. A contagem é realizada com count, conforme solicitado, sem set ou dict.

```python
def frequencias(numeros: list[int]) -> list[list[int]]:
    vistos = []
    resultado = []
    for numero in numeros:
        if numero not in vistos:
            vistos.append(numero)
            resultado.append([numero, numeros.count(numero)])
    return resultado


if __name__ == "__main__":
    print(frequencias([3, 2, 3, 5, 2, 3]))
```

## Questão 69

**Comentário:** Só inclui valores ausentes em b e ainda não inseridos no resultado. append cria a resposta sem mexer nas listas recebidas.

```python
def diferenca(a: list[int], b: list[int]) -> list[int]:
    resultado = []
    for numero in a:
        if numero not in b and numero not in resultado:
            resultado.append(numero)
    return resultado


if __name__ == "__main__":
    a = [5, 2, 5, 8, 3, 2]
    b = [2, 9]
    print(diferenca(a, b))  # [5, 8, 3]
    print("a:", a, "b:", b)
```

## Questão 70

**Comentário:** O duplo for percorre linhas e colunas e acumula simultaneamente os totais por funcionário e por dia. Em empate, index retorna o primeiro maior.

```python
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
```

## Questão 71

**Comentário:** O fatiamento só copia a lista externa; os registros internos ainda são compartilhados. A compreensão de lista copia também cada sublista (um nível de aninhamento).

```python
def copiar_registros(dados: list[list]) -> list[list]:
    """Copia a lista externa e cada sublista, sem compartilhar registros."""
    return [registro.copy() for registro in dados]


def demonstrar() -> None:
    dados = [["Ana", 7.0], ["Beto", 8.0]]
    copia = dados[:]  # Apenas a lista externa é nova.
    copia[0][1] = 10.0
    print("Após cópia rasa - dados:", dados)
    print("Após cópia rasa - copia:", copia)
    independente = copiar_registros(dados)
    independente[0][1] = 6.0
    print("Dados preservados:", dados)
    print("Cópia independente:", independente)


if __name__ == "__main__":
    demonstrar()
```

## Questão 72

**Comentário:** A chamada recursiva usa um expoente sempre menor até atingir zero. Não emprega ** nem pow.

```python
def potencia(base: int | float, expoente: int) -> int | float:
    if not isinstance(expoente, int) or expoente < 0:
        raise ValueError("O expoente deve ser inteiro não negativo.")
    if expoente == 0:  # Caso base.
        return 1
    return base * potencia(base, expoente - 1)  # Reduz o expoente.


if __name__ == "__main__":
    for par in [(2, 5), (7, 0), (-2, 3)]:
        print(par, "->", potencia(*par))
```

## Questão 73

**Comentário:** A cada chamada trata somente o primeiro caractere e continua com o resto da string. O caso base encerra na string vazia, sem replace ou laços.

```python
def remover_caractere(texto: str, c: str) -> str:
    if len(c) != 1:
        raise ValueError("Informe um único caractere.")
    if not texto:  # Caso base.
        return ""
    primeiro = "" if texto[0] == c else texto[0]
    return primeiro + remover_caractere(texto[1:], c)


if __name__ == "__main__":
    print(remover_caractere("banana", "a"))  # bnn
    print(remover_caractere("casa", "z"))  # casa
    print(remover_caractere("", "a"))  # string vazia
```

## Questão 74

**Comentário:** Quando o elemento é uma sublista, a função chama a si mesma e soma resultados parciais. O laço percorre o nível atual; nenhuma variável global é necessária.

```python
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
```

## Questão 75

**Comentário:** Um único percurso lê cada linha, faz split, calcula a média e escreve o resultado. O retorno contém totais e None se não houver alunos.

```python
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
```
