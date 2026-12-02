from src.estrategia import EstrategiaEloPadrao, EstrategiaTorneioBonus
from src.fabrica_partida import FabricaPartida
from src.jogador import Jogador
from src.torneio import Torneio


def exibir_ranking(titulo: str, torneio: Torneio) -> None:
    print(f"\n=== {titulo} ({torneio.estado}) ===")
    for posicao, jogador in enumerate(torneio.gerar_ranking(), start=1):
        print(f"{posicao}º lugar: {jogador}")


def main() -> None:
    torneio = Torneio(
        nome="Copa Sul de Xadrez",
        estrategia_rating=EstrategiaEloPadrao(),
    )

    j1 = Jogador("Lucas", rating=1350)
    j2 = Jogador("Sabrina", rating=1420)
    j3 = Jogador("Mateus", rating=1280)
    j4 = Jogador("Ana", rating=1500)

    print("1. Inscrevendo jogadores...")
    for jogador in (j1, j2, j3, j4):
        torneio.inscrever_jogador(jogador)

    print("2. Iniciando o torneio...")
    torneio.iniciar()

    # Demonstrando bloqueio do State: não pode inscrever jogador após iniciar
    try:
        torneio.inscrever_jogador(Jogador("Extra", rating=1100))
    except RuntimeError as erro:
        print(f"Bloqueio esperado no estado '{torneio.estado}': {erro}")

    print("\n3. Criando e registrando partidas via Factory + Strategy...")
    p1 = FabricaPartida.criar("blitz", j1, j4, "brancas")      # Zebra de Lucas contra Ana
    p2 = FabricaPartida.criar("rapida", j2, j3, "empate")
    torneio.registrar_partida(p1)
    torneio.registrar_partida(p2)

    # Troca dinâmica de Strategy em tempo de execução
    torneio.estrategia_rating = EstrategiaTorneioBonus()
    p3 = FabricaPartida.criar("classica", j3, j4, "brancas")  # Zebra de Mateus contra Ana com bônus
    p4 = FabricaPartida.criar("blitz", j2, j1, "pretas")
    torneio.registrar_partida(p3)
    torneio.registrar_partida(p4)

    print("\nPartidas disputadas:")
    for partida in torneio.partidas:
        print(f" - {partida} (Duração estimada: {partida.duracao_estimada_min()} min)")

    torneio.finalizar()
    exibir_ranking("Classificação Final", torneio)


if __name__ == "__main__":
    main()
