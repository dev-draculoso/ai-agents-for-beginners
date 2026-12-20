"""Testes do desafio do Módulo 01. Não altere este arquivo."""

import copy
import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))

from desafio import (  # noqa: E402
    Hotel,
    PlataformaReservas,
    agente_reflexo_email,
    agente_utilidade_reservar,
    atuador_reservar,
    sensor_hoteis_disponiveis,
    utilidade,
)


@pytest.fixture
def ambiente() -> PlataformaReservas:
    return PlataformaReservas(
        hoteis=[
            Hotel("Barato Ruim", "Lisboa", 80, 2.5, 3),
            Hotel("Equilibrado", "Lisboa", 150, 4.6, 1),
            Hotel("Luxo", "Lisboa", 400, 4.9, 5),
            Hotel("Lotado", "Lisboa", 120, 5.0, 0),
            Hotel("Outro Lugar", "Porto", 90, 4.8, 2),
        ]
    )


# --- Sensor ---------------------------------------------------------------

def test_sensor_filtra_cidade_e_disponibilidade(ambiente):
    nomes = {h.nome for h in sensor_hoteis_disponiveis(ambiente, "Lisboa")}
    assert nomes == {"Barato Ruim", "Equilibrado", "Luxo"}


def test_sensor_ignora_capitalizacao(ambiente):
    assert {h.nome for h in sensor_hoteis_disponiveis(ambiente, "porto")} == {"Outro Lugar"}


def test_sensor_nao_modifica_ambiente(ambiente):
    antes = copy.deepcopy(ambiente)
    sensor_hoteis_disponiveis(ambiente, "Lisboa")
    assert ambiente == antes


def test_sensor_cidade_inexistente(ambiente):
    assert sensor_hoteis_disponiveis(ambiente, "Tóquio") == []


# --- Atuador --------------------------------------------------------------

def test_atuador_reserva_com_sucesso(ambiente):
    assert atuador_reservar(ambiente, "Equilibrado") is True
    assert ambiente._buscar("Equilibrado").quartos_livres == 0
    assert ambiente.reservas == ["Equilibrado"]


def test_atuador_hotel_lotado(ambiente):
    antes = copy.deepcopy(ambiente)
    assert atuador_reservar(ambiente, "Lotado") is False
    assert ambiente == antes


def test_atuador_hotel_inexistente(ambiente):
    antes = copy.deepcopy(ambiente)
    assert atuador_reservar(ambiente, "Fantasma") is False
    assert ambiente == antes


# --- Agente reflexo -------------------------------------------------------

@pytest.mark.parametrize(
    "assunto, esperado",
    [
        ("Reclamação sobre voo atrasado", "sac"),
        ("RECLAMACAO urgente", "sac"),
        ("minha reclamação", "sac"),
        ("Dúvida sobre bagagem", "caixa_entrada"),
        ("", "caixa_entrada"),
    ],
)
def test_agente_reflexo(assunto, esperado):
    assert agente_reflexo_email(assunto) == esperado


# --- Utilidade ------------------------------------------------------------

def test_utilidade_acima_do_orcamento():
    assert utilidade(Hotel("X", "A", 300, 5.0, 1), 200) == float("-inf")


def test_utilidade_formula():
    assert math.isclose(utilidade(Hotel("X", "A", 150, 4.0, 1), 200), 8.25)


def test_agente_utilidade_escolhe_melhor(ambiente):
    # Barato Ruim: 2.5*2 + 120/200 = 5.6 | Equilibrado: 4.6*2 + 50/200 = 9.45
    # Luxo: acima do orçamento | Lotado: sem quartos (o sensor nem deve vê-lo)
    assert agente_utilidade_reservar(ambiente, "Lisboa", 200) == "Equilibrado"
    assert ambiente.reservas == ["Equilibrado"]


def test_agente_utilidade_sem_opcao(ambiente):
    antes = copy.deepcopy(ambiente)
    assert agente_utilidade_reservar(ambiente, "Lisboa", 50) is None
    assert ambiente == antes


def test_agente_utilidade_segunda_reserva_muda_escolha(ambiente):
    # Depois que o Equilibrado lota, o agente deve se adaptar ao novo estado.
    assert agente_utilidade_reservar(ambiente, "Lisboa", 200) == "Equilibrado"
    assert agente_utilidade_reservar(ambiente, "Lisboa", 200) == "Barato Ruim"
