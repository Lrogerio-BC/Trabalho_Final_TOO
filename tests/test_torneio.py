import unittest
from src.estrategia import EstrategiaEloPadrao, EstrategiaTorneioBonus
from src.fabrica_partida import FabricaPartida
from src.jogador import Jogador
from src.partida import PartidaBlitz, PartidaClassica, PartidaRapida
from src.torneio import Torneio


class TestTorneioXadrez(unittest.TestCase):
    def setUp(self) -> None:
        self.lucas = Jogador("Lucas", rating=1300)
        self.sabrina = Jogador("Sabrina", rating=1450)
        self.torneio = Torneio("Torneio Teste", EstrategiaEloPadrao())

    def test_encapsulamento_e_validacoes_jogador(self) -> None:
        with self.assertRaises(ValueError):
            Jogador("   ", rating=1200)
        with self.assertRaises(ValueError):
            Jogador("Lucas", rating=50)

        self.lucas.rating = 1380
        self.assertEqual(self.lucas.rating, 1380)

    def test_factory_cria_subclasses_corretas(self) -> None:
        self.assertIsInstance(
            FabricaPartida.criar("blitz", self.lucas, self.sabrina, "brancas"),
            PartidaBlitz,
        )
        self.assertIsInstance(
            FabricaPartida.criar("rapida", self.lucas, self.sabrina, "empate"),
            PartidaRapida,
        )
        self.assertIsInstance(
            FabricaPartida.criar("classica", self.lucas, self.sabrina, "pretas"),
            PartidaClassica,
        )

    def test_state_bloqueia_operacoes_fora_da_fase(self) -> None:
        self.torneio.inscrever_jogador(self.lucas)
        with self.assertRaises(ValueError):
            self.torneio.iniciar()

        self.torneio.inscrever_jogador(self.sabrina)
        self.torneio.iniciar()

        with self.assertRaises(RuntimeError):
            self.torneio.inscrever_jogador(Jogador("Terceiro", 1200))

    def test_strategy_bonus_zebra_aumenta_rating_extra(self) -> None:
        partida = FabricaPartida.criar("classica", self.lucas, self.sabrina, "brancas")

        novo_rb_padrao, _ = EstrategiaEloPadrao().calcular_novos_ratings(partida)
        novo_rb_bonus, _ = EstrategiaTorneioBonus().calcular_novos_ratings(partida)

        self.assertEqual(novo_rb_bonus, novo_rb_padrao + 5)

    def test_fluxo_completo_e_ranking(self) -> None:
        self.torneio.inscrever_jogador(self.lucas)
        self.torneio.inscrever_jogador(self.sabrina)
        self.torneio.iniciar()

        partida = FabricaPartida.criar("blitz", self.lucas, self.sabrina, "brancas")
        self.torneio.registrar_partida(partida)
        self.torneio.finalizar()

        ranking = self.torneio.gerar_ranking()
        self.assertEqual(ranking[0], self.lucas)
        self.assertEqual(ranking[0].pontos_torneio, 1.0)
        self.assertEqual(self.torneio.estado, "Finalizado")


if __name__ == "__main__":
    unittest.main()
