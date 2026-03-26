import pytest
from app.calculos import dividir_conta, calcular_total_com_desconto

def test_pedido_vazio(pedido_vazio):
    total = calcular_total_com_desconto(pedido_vazio)
    assert total == 0

def test_sem_desconto(pedido_simples):
   total = calcular_total_com_desconto(pedido_simples)
   assert total == 40.0

def test_com_desconto(pedido_premium):
   total = calcular_total_com_desconto(pedido_premium)
   assert total == 99.0


def test_deve_falhar_ao_dividir_por_zero(pedido_simples):
   with pytest.raises(ZeroDivisionError):
       dividir_conta(pedido_simples, 0)



