"""Testes reproduzíveis dos 25 exercícios (biblioteca padrão unittest)."""
from __future__ import annotations

import importlib.util
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main, mock

PASTA = Path(__file__).parent / "codigos"


def questao(numero: int):
    """Carrega o arquivo independente da questão, sem executá-lo como script."""
    caminho = PASTA / f"q{numero}.py"
    spec = importlib.util.spec_from_file_location(f"q{numero}", caminho)
    modulo = importlib.util.module_from_spec(spec)
    assert spec is not None and spec.loader is not None
    import sys
    sys.modules[spec.name] = modulo
    spec.loader.exec_module(modulo)
    return modulo


class TestesGabarito(TestCase):
    def test_51(self):
        m = questao(51)
        self.assertEqual(m.calcular_compra(4, 10), (40, 0, 40))
        self.assertEqual(m.calcular_compra(5, 10), (50, 2.5, 47.5))
        self.assertEqual(m.calcular_compra(10, 10), (100, 10, 90))
        with self.assertRaises(ValueError):
            m.calcular_compra(0, 10)
        with self.assertRaises(ValueError):
            m.calcular_compra(1, -2)

    def test_52(self):
        f = questao(52).pode_inscrever
        self.assertFalse(f(15, True, 2))
        self.assertTrue(f(16, True, 2))
        self.assertFalse(f(17, False, 2))
        self.assertTrue(f(18, False, 1))
        self.assertFalse(f(18, True, 0))

    def test_53(self):
        f = questao(53).classificar_triangulo
        self.assertEqual(f(3, 3, 3), "equilátero")
        self.assertEqual(f(3, 3, 5), "isósceles")
        self.assertEqual(f(3, 4, 5), "escaleno")
        self.assertEqual(f(1, 2, 3), "inválido")
        self.assertEqual(f(-1, 2, 2), "inválido")

    def test_54(self):
        m = questao(54)
        self.assertEqual([m.eh_bissexto(x) for x in (1900, 2000, 2024, 2023)],
                         [False, True, True, False])
        self.assertEqual(m.anos_bissextos(2020, 2028), [2020, 2024, 2028])
        with self.assertRaises(ValueError):
            m.anos_bissextos(2028, 2020)

    def test_55(self):
        f = questao(55).conferir_pagamento
        self.assertEqual(f(100.0, 100.009)[0], "Quitado")
        self.assertEqual(f(100, 99.50)[0], "Valor a receber")
        self.assertEqual(f(100, 105)[0], "Valor pago a mais")

    def test_56(self):
        m = questao(56)
        self.assertEqual(m.estatisticas_notas([7, 6, 5, 4, 9, 8]),
                         (6.5, 9, 4, 2))
        with self.assertRaises(ValueError):
            m.estatisticas_notas([])
        with mock.patch("builtins.input", side_effect=["abc", "12", "7"]), redirect_stdout(StringIO()):
            self.assertEqual(m.ler_nota(), 7)

    def test_57(self):
        m = questao(57)
        self.assertEqual(m.media_ponderada(7, 7), 7)
        with mock.patch("builtins.input", side_effect=["7"] * 24):
            saida = StringIO()
            with redirect_stdout(saida):
                m.executar()
        self.assertEqual(saida.getvalue().count("Aprovados: 4"), 3)
        self.assertIn("Maior média da instituição: 7.00", saida.getvalue())

    def test_58(self):
        m = questao(58)
        caixa = m.CaixaEletronico()
        caixa.depositar(50)
        caixa.sacar(20)
        self.assertEqual(caixa.saldo, 130)
        with self.assertRaises(ValueError):
            caixa.sacar(1000)
        with self.assertRaises(ValueError):
            caixa.depositar(0)
        with mock.patch("builtins.input", side_effect=["3", "0"]), redirect_stdout(StringIO()) as buffer:
            m.executar()
        self.assertIn("Saldo: R$ 100.00", buffer.getvalue())

    def test_59(self):
        saida = StringIO()
        with redirect_stdout(saida):
            questao(59).imprimir_padrao()
        self.assertEqual(saida.getvalue(), "1 \n2 4 \n3 6 9 \n")

    def test_60(self):
        r = questao(60).selecionar_numeros(20)
        self.assertEqual(r, [3, 5, 6, 9, 10, 12, 18, 20])
        self.assertEqual(len(r), 8)

    def test_61(self):
        f = questao(61).ultima_posicao
        self.assertEqual(f("banana", "a"), 5)
        self.assertEqual(f("banana", "z"), -1)
        self.assertEqual(f("", "a"), -1)

    def test_62(self):
        f = questao(62).conta_ocorrencias
        self.assertEqual(f("banana", "ana"), 2)
        self.assertEqual(f("aaaa", "aa"), 3)
        self.assertEqual(f("abc", ""), 0)
        self.assertEqual(f("", "abc"), 0)

    def test_63(self):
        f = questao(63).codigo_valido
        self.assertTrue(f("ABC-1234"))
        for val in ("AbC-1234", "ABC1234", "ABC-12A4", "AÇC-1234", "ABC-12345"):
            self.assertFalse(f(val))

    def test_64(self):
        f = questao(64).reorganizar
        self.assertEqual(f("casa-verde"), "verde&casa")
        for item in ("-casa", "casa-", "a-b-c", "sem"):
            self.assertEqual(f(item), item)

    def test_65(self):
        m = questao(65)
        self.assertEqual(m.proxima_letra("Z"), "A")
        self.assertEqual(m.proxima_letra("z"), "z")
        self.assertEqual(m.transformar_frase("ABC XYZ! abc 123"),
                         "BCD YZA! abc 123")

    def test_66(self):
        original = [4, 9, 5, 10]
        self.assertEqual(questao(66).posicoes_acima(original, 5), [[1, 9], [3, 10]])
        self.assertEqual(original, [4, 9, 5, 10])

    def test_67(self):
        m = questao(67)
        rec = m.Recepcao()
        rec.adicionar(" Ana ")
        rec.urgente("Beto")
        self.assertEqual(rec.consultar(), ["Beto", "Ana"])
        self.assertEqual(rec.atender(), "Beto")
        self.assertEqual(rec.atender(), "Ana")
        with self.assertRaises(IndexError):
            rec.atender()
        with self.assertRaises(ValueError):
            rec.adicionar("    ")
        rec.adicionar("Cris")
        clone = rec.consultar()
        clone.clear()
        self.assertEqual(rec.consultar(), ["Cris"])

    def test_68(self):
        f = questao(68).frequencias
        self.assertEqual(f([3, 2, 3, 5, 2, 3]), [[3, 3], [2, 2], [5, 1]])
        self.assertEqual(f([]), [])

    def test_69(self):
        f = questao(69).diferenca
        a, b = [5, 2, 5, 8, 3, 2], [2, 9]
        self.assertEqual(f(a, b), [5, 8, 3])
        self.assertEqual(a, [5, 2, 5, 8, 3, 2])
        self.assertEqual(b, [2, 9])

    def test_70(self):
        m = questao(70)
        val = [[100, 200, 150], [90, 80, 100],
               [250, 100, 200], [200, 200, 100]]
        self.assertEqual(m.resumir_vendas(val),
                         ([450.0, 270.0, 550.0, 500.0],
                          [640.0, 580.0, 550.0], 1770.0, 2))
        with self.assertRaises(ValueError):
            m.resumir_vendas([[1, 2]])

    def test_71(self):
        m = questao(71)
        dados = [["Ana", 7.0], ["Beto", 8.0]]
        raso = dados[:]
        raso[0][1] = 10.0
        self.assertEqual(dados[0][1], 10.0)
        independente = m.copiar_registros(dados)
        independente[0][1] = 6.0
        self.assertEqual(dados[0][1], 10.0)

    def test_72(self):
        f = questao(72).potencia
        self.assertEqual(f(2, 5), 32)
        self.assertEqual(f(7, 0), 1)
        self.assertEqual(f(-2, 3), -8)
        with self.assertRaises(ValueError):
            f(2, -1)

    def test_73(self):
        f = questao(73).remover_caractere
        self.assertEqual(f("banana", "a"), "bnn")
        self.assertEqual(f("casa", "z"), "casa")
        self.assertEqual(f("", "a"), "")

    def test_74(self):
        f = questao(74).estatisticas_pares
        self.assertEqual(f([2, [-4, 6], [3, [8, 0]]]), [3, 16])
        self.assertEqual(f([]), [0, 0])
        self.assertEqual(f([[-2], [0, -4]]), [0, 0])

    def test_75(self):
        m = questao(75)
        with TemporaryDirectory() as tmp:
            origem, destino = Path(tmp) / 'notas.txt', Path(tmp) / 'resultado.txt'
            origem.write_text('Ana,8.0,7.0\n\nBeto,5.0,6.0\n', encoding='utf-8')
            self.assertEqual(m.processar_notas(origem, destino), (2, 1, 6.5))
            self.assertEqual(destino.read_text(encoding='utf-8'),
                             'Ana,7.5,Aprovado\nBeto,5.5,Reprovado\n')
            origem.write_text('\n', encoding='utf-8')
            self.assertEqual(m.processar_notas(origem, destino), (0, 0, None))
            self.assertEqual(destino.read_text(encoding='utf-8'), '')


if __name__ == '__main__':
    main(verbosity=2)
