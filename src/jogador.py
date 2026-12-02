class Jogador:
    def __init__(self, nome: str, rating: int = 1200) -> None:
        self.nome = nome
        self.rating = rating
        self._vitorias = 0
        self._empates = 0
        self._derrotas = 0

    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("Nome do jogador não pode ser vazio.")
        self._nome = valor.strip()

    @property
    def rating(self) -> int:
        return self._rating

    @rating.setter
    def rating(self, valor: int) -> None:
        if valor < 100:
            raise ValueError("Rating deve ser maior ou igual a 100.")
        self._rating = int(valor)

    @property
    def vitorias(self) -> int:
        return self._vitorias

    @property
    def empates(self) -> int:
        return self._empates

    @property
    def derrotas(self) -> int:
        return self._derrotas

    @property
    def pontos_torneio(self) -> float:
        return self._vitorias * 1.0 + self._empates * 0.5

    def registrar_resultado(self, pontuacao_obtida: float, novo_rating: int) -> None:
        self.rating = novo_rating
        if pontuacao_obtida == 1.0:
            self._vitorias += 1
        elif pontuacao_obtida == 0.5:
            self._empates += 1
        elif pontuacao_obtida == 0.0:
            self._derrotas += 1
        else:
            raise ValueError("Pontuação da partida deve ser 0.0, 0.5 ou 1.0.")

    def __str__(self) -> str:
        return (
            f"{self._nome} (Rating: {self._rating} | "
            f"V: {self._vitorias} E: {self._empates} D: {self._derrotas} | "
            f"Pts: {self.pontos_torneio:.1f})"
        )
