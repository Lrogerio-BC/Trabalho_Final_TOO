from src.jogador import Jogador
from src.partida import Partida, PartidaBlitz, PartidaClassica, PartidaRapida


class FabricaPartida:
    """Design Pattern Factory: centraliza a criação das subclasses de Partida."""

    _TIPOS = {
        "blitz": PartidaBlitz,
        "rapida": PartidaRapida,
        "rápida": PartidaRapida,
        "classica": PartidaClassica,
        "clássica": PartidaClassica,
    }

    @classmethod
    def criar(
        cls, modalidade: str, brancas: Jogador, pretas: Jogador, resultado: str
    ) -> Partida:
        chave = modalidade.strip().lower()
        classe_partida = cls._TIPOS.get(chave)
        if not classe_partida:
            raise ValueError(
                f"Modalidade '{modalidade}' inválida. Use: blitz, rapida ou classica."
            )
        return classe_partida(brancas, pretas, resultado)
