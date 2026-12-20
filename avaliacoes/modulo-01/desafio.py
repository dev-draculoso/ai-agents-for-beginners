"""Desafio do Módulo 01: ambiente, sensores, atuadores e tipos de agente.

Implemente as partes marcadas com TODO. Não precisa de Azure nem de LLM:
o objetivo é mostrar que você entende os conceitos da lição em código.

Rode os testes com:
    python -m pytest avaliacoes/modulo-01 -v
"""

from dataclasses import dataclass, field


@dataclass
class Hotel:
    nome: str
    cidade: str
    preco_diaria: float
    nota: float  # avaliação de 0 a 5
    quartos_livres: int


@dataclass
class PlataformaReservas:
    """O AMBIENTE onde o agente atua. Não altere esta classe."""

    hoteis: list[Hotel]
    reservas: list[str] = field(default_factory=list)

    def _buscar(self, nome: str) -> Hotel:
        for hotel in self.hoteis:
            if hotel.nome == nome:
                return hotel
        raise KeyError(nome)


# ---------------------------------------------------------------------------
# 1. SENSOR: lê o estado do ambiente sem modificá-lo.
# ---------------------------------------------------------------------------
def sensor_hoteis_disponiveis(ambiente: PlataformaReservas, cidade: str) -> list[Hotel]:
    """Retorna os hotéis da cidade com pelo menos um quarto livre.

    A comparação de cidade não deve diferenciar maiúsculas de minúsculas.
    """
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------------------
# 2. ATUADOR: muda o estado do ambiente.
# ---------------------------------------------------------------------------
def atuador_reservar(ambiente: PlataformaReservas, nome_hotel: str) -> bool:
    """Reserva um quarto no hotel indicado.

    - Se houver quarto livre: decrementa quartos_livres, adiciona o nome do
      hotel em ambiente.reservas e retorna True.
    - Se não houver quarto livre ou o hotel não existir: não muda nada e
      retorna False.
    """
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------------------
# 3. AGENTE REFLEXO SIMPLES: regra fixa, sem memória, sem planejamento.
# ---------------------------------------------------------------------------
def agente_reflexo_email(assunto: str) -> str:
    """Retorna "sac" se o assunto contém "reclamação" ou "reclamacao"
    (qualquer capitalização); caso contrário, retorna "caixa_entrada".
    """
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------------------
# 4. AGENTE BASEADO EM UTILIDADE: escolhe a MELHOR opção, não só uma válida.
# ---------------------------------------------------------------------------
def utilidade(hotel: Hotel, orcamento_diaria: float) -> float:
    """Pontua um hotel para o usuário.

    Regras:
    - Acima do orçamento: retorna float("-inf") (opção inaceitável).
    - Caso contrário: utilidade = nota * 2 + (orcamento_diaria - preco_diaria) / orcamento_diaria
      (premia boa avaliação e economia; a nota pesa mais).
    """
    # TODO
    raise NotImplementedError


def agente_utilidade_reservar(
    ambiente: PlataformaReservas, cidade: str, orcamento_diaria: float
) -> str | None:
    """Usa o SENSOR para ver as opções, escolhe a de maior utilidade e usa o
    ATUADOR para reservar. Retorna o nome do hotel reservado, ou None se não
    houver opção aceitável (nesse caso, nada é reservado).
    """
    # TODO
    raise NotImplementedError
