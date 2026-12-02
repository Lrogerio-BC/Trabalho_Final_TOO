from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.jogador import Jogador
    from src.partida import Partida
    from src.torneio import Torneio


class EstadoTorneio(ABC):
    """Design Pattern State: controla o comportamento do Torneio conforme sua fase."""

    @abstractmethod
    def nome(self) -> str:
        """Nome do estado atual."""

    def inscrever_jogador(self, torneio: Torneio, jogador: Jogador) -> None:
        raise RuntimeError(
            f"Não é possível inscrever jogadores quando o torneio está '{self.nome()}'."
        )

    def iniciar(self, torneio: Torneio) -> None:
        raise RuntimeError(
            f"Não é possível iniciar o torneio a partir do estado '{self.nome()}'."
        )

    def registrar_partida(self, torneio: Torneio, partida: Partida) -> None:
        raise RuntimeError(
            f"Não é possível registrar partidas quando o torneio está '{self.nome()}'."
        )

    def finalizar(self, torneio: Torneio) -> None:
        raise RuntimeError(
            f"Não é possível finalizar o torneio a partir do estado '{self.nome()}'."
        )


class InscricoesAbertas(EstadoTorneio):
    def nome(self) -> str:
        return "Inscrições Abertas"

    def inscrever_jogador(self, torneio: Torneio, jogador: Jogador) -> None:
        torneio._adicionar_participante_interno(jogador)

    def iniciar(self, torneio: Torneio) -> None:
        if len(torneio.participantes) < 2:
            raise ValueError("É necessário ter pelo menos 2 jogadores inscritos para iniciar.")
        torneio._alterar_estado(EmAndamento())


class EmAndamento(EstadoTorneio):
    def nome(self) -> str:
        return "Em Andamento"

    def registrar_partida(self, torneio: Torneio, partida: Partida) -> None:
        torneio._processar_partida_interna(partida)

    def finalizar(self, torneio: Torneio) -> None:
        if not torneio.partidas:
            raise ValueError("Registre ao menos uma partida antes de finalizar o torneio.")
        torneio._alterar_estado(Finalizado())


class Finalizado(EstadoTorneio):
    def nome(self) -> str:
        return "Finalizado"
