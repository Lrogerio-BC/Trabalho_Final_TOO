from src.estado_torneio import EstadoTorneio, InscricoesAbertas
from src.estrategia import EstrategiaEloPadrao, EstrategiaRating
from src.jogador import Jogador
from src.partida import Partida


class Torneio:
    def __init__(
        self, nome: str, estrategia_rating: EstrategiaRating | None = None
    ) -> None:
        if not nome or not nome.strip():
            raise ValueError("Nome do torneio não pode ser vazio.")
        self._nome = nome.strip()
        self._participantes: list[Jogador] = []
        self._partidas: list[Partida] = []
        self._estado: EstadoTorneio = InscricoesAbertas()
        self._estrategia_rating: EstrategiaRating = (
            estrategia_rating or EstrategiaEloPadrao()
        )

    @property
    def nome(self) -> str:
        return self._nome

    @property
    def estado(self) -> str:
        return self._estado.nome()

    @property
    def estrategia_rating(self) -> EstrategiaRating:
        return self._estrategia_rating

    @estrategia_rating.setter
    def estrategia_rating(self, nova_estrategia: EstrategiaRating) -> None:
        self._estrategia_rating = nova_estrategia

    @property
    def participantes(self) -> list[Jogador]:
        return list(self._participantes)

    @property
    def partidas(self) -> list[Partida]:
        return list(self._partidas)

    def _alterar_estado(self, novo_estado: EstadoTorneio) -> None:
        self._estado = novo_estado

    def _adicionar_participante_interno(self, jogador: Jogador) -> None:
        if jogador in self._participantes:
            raise ValueError(f"Jogador '{jogador.nome}' já está inscrito.")
        self._participantes.append(jogador)

    def _processar_partida_interna(self, partida: Partida) -> None:
        if (
            partida.brancas not in self._participantes
            or partida.pretas not in self._participantes
        ):
            raise ValueError("Ambos os jogadores devem estar inscritos no torneio.")

        novo_rb, novo_rp = self._estrategia_rating.calcular_novos_ratings(partida)
        partida.brancas.registrar_resultado(partida.pontuacao_brancas(), novo_rb)
        partida.pretas.registrar_resultado(partida.pontuacao_pretas(), novo_rp)
        self._partidas.append(partida)

    def inscrever_jogador(self, jogador: Jogador) -> None:
        self._estado.inscrever_jogador(self, jogador)

    def iniciar(self) -> None:
        self._estado.iniciar(self)

    def registrar_partida(self, partida: Partida) -> None:
        self._estado.registrar_partida(self, partida)

    def finalizar(self) -> None:
        self._estado.finalizar(self)

    def gerar_ranking(self) -> list[Jogador]:
        return sorted(
            self._participantes,
            key=lambda j: (j.pontos_torneio, j.rating, j.vitorias),
            reverse=True,
        )
