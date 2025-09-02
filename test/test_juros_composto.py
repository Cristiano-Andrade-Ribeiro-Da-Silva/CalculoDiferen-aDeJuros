import pytest
from calculos.calculadora_financeira import calcular_juros_compostos


def test_calcular_juros_composto_capital_negativo():

    entrada_01 = -1
    entrada_02 = 1
    entrada_03 = 1

    with pytest.raises(ValueError, match = "O capital investido não pode ser negativo."):
        calcular_juros_compostos(entrada_01, entrada_02, entrada_03)


def test_calcular_juros_composto_taxa_negativo():

    entrada_01 = 1
    entrada_02 = -1
    entrada_03 = 1

    with pytest.raises(ValueError, match = "A taxa de juros não pode ser negativa."):
        calcular_juros_compostos(entrada_01, entrada_02, entrada_03)


def test_calcular_juros_composto_tempo_negativo():

    entrada_01 = 1
    entrada_02 = 1
    entrada_03 = -1

    with pytest.raises(ValueError, match = "O tempo não pode ser negativo."):
        calcular_juros_compostos(entrada_01, entrada_02, entrada_03)
    