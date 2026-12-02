from abc import ABC, abstractmethod
from src.jogador import Jogador


class Partida(ABC):
    def __init__(self, brancas: Jogador, pretas: Jogador, resultado: str) -> None:
        if brancas is pretas:
            raise ValueError("Um jogador não pode enfrentar a si mesmo.")
        resultado_limpo = resultado.strip().lower()
        if resultado_limpo not in {"brancas", "pretas", "empate"}:
            raise ValueError("Resultado inválido. Use 'brancas', 'pretas' ou 'empate'.")

        self._brancas = brancas
        self._pretas = pretas
        self._resultado = resultado_limpo

    @property
    def brancas(self) -> Jogador:
        return self._brancas

    @property
    def pretas(self) -> Jogador:
        return self._pretas

    @property
    def resultado(self) -> str:
        return self._resultado

    def pontuacao_brancas(self) -> float:
        if self._resultado == "brancas":
            return 1.0
        if self._resultado == "empate":
            return 0.5
        return 0.0

    def pontuacao_pretas(self) -> float:
        return 1.0 - self.pontuacao_brancas()

    @abstractmethod
    def modalidade(self) -> str:
        """Retorna o nome da modalidade."""

    @abstractmethod
    def fator_k(self) -> int:
        """Retorna o fator K de ajuste de rating para a modalidade."""

    @abstractmethod
    def duracao_estimada_min(self) -> int:
        """Retorna a duração estimada da partida em minutos."""

    def __str__(self) -> str:
        return (
            f"[{self.modalidade()}] {self._brancas.nome} vs {self._pretas.nome} "
            f"-> Resultado: {self._resultado}"
        )


class PartidaBlitz(Partida):
    def modalidade(self) -> str:
        return "Blitz"

    def fator_k(self) -> int:
        return 20

    def duracao_estimada_min(self) -> int:
        return 6


class PartidaRapida(Partida):
    def modalidade(self) -> str:
        return "Rápida"

    def fator_k(self) -> int:
        return 24

    def duracao_estimada_min(self) -> int:
        return 25


class PartidaClassica(Partida):
    def modalidade(self) -> str:
        return "Clássica"

    def fator_k(self) -> int:
        return 32

    def duracao_estimada_min(self) -> int:
        return 90
