import pytest
from app.pagamento import finalizar_compra

def test_deve_verificar_fraude_antes_de_cobrar(mocker):
   mock_gateway = mocker.Mock()

   pedido = {
       "endereco_entrega": "Rua Z",
       "itens": [{"nome": "Pizza", "preco": 50}]
   }

   finalizar_compra(pedido, mock_gateway)

   roteiro_esperado = [
       mocker.call.verificar_fraude(pedido),
       mocker.call.cobrar(pedido)
   ]

   mock_gateway.assert_has_calls(roteiro_esperado, any_order=False)

