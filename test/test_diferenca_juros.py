from documentos.calculadora_financeira import calcular_diferenca_juros

def test_calcular_diferenca_juros():

    entrada_01 = 10
    entrada_02 = 10
    entrada_03 = 10
    
    calcular_diferenca_juros(entrada_01, entrada_02, entrada_03)
