from abc import ABC, abstractmethod
from src.partida import Partida


class EstrategiaRating(ABC):
    """Design Pattern Strategy: define a interface para cálculo de variação de rating."""

    @abstractmethod
    def nome(self) -> str:
        """Nome da estratégia."""

    @abstractmethod
    def calcular_novos_ratings(self, partida: Partida) -> tuple[int, int]:
        """Retorna (novo_rating_brancas, novo_rating_pretas)."""


class EstrategiaEloPadrao(EstrategiaRating):
    """Cálculo Elo tradicional baseado na expectativa de resultado e fator K da partida."""

    def nome(self) -> str:
        return "Elo Padrão"

    def calcular_novos_ratings(self, partida: Partida) -> tuple[int, int]:
        rb = partida.brancas.rating
        rp = partida.pretas.rating
        k = partida.fator_k()

        expectativa_b = 1 / (1 + 10 ** ((rp - rb) / 400))
        expectativa_p = 1 - expectativa_b

        novo_rb = round(rb + k * (partida.pontuacao_brancas() - expectativa_b))
        novo_rp = round(rp + k * (partida.pontuacao_pretas() - expectativa_p))
        return max(100, novo_rb), max(100, novo_rp)


class EstrategiaTorneioBonus(EstrategiaRating):
    """Concede bônus extra de +5 pontos de rating ao vencer adversário mais forte."""

    def nome(self) -> str:
        return "Elo com Bônus de Zebra"

    def calcular_novos_ratings(self, partida: Partida) -> tuple[int, int]:
        base = EstrategiaEloPadrao()
        novo_rb, novo_rp = base.calcular_novos_ratings(partida)

        if partida.resultado == "brancas" and partida.brancas.rating < partida.pretas.rating:
            novo_rb += 5
        elif partida.resultado == "pretas" and partida.pretas.rating < partida.brancas.rating:
            novo_rp += 5

        return novo_rb, novo_rp
