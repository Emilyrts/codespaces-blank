import pytest
from app.validador import validar_pedido


def test_pedido_valido():
   pedido = {
       "endereco_entrega": "Rua X",
       "itens": [
           {"nome": "Hamburguer", "preco": 15},
           {"nome": "Refri", "preco": 10}
       ]
   }
   assert validar_pedido(pedido) is True


def test_pedido_sem_itens(pedido_vazio):
   assert validar_pedido(pedido_vazio) is False


def test_pedido_valor_minimo():
   pedido = {
       "endereco_entrega": "Rua Y",
       "itens": [{"nome": "Agua", "preco": 10}]
   }
   assert validar_pedido(pedido) is False


def test_pedido_sem_endereco():
   pedido = {
       "itens": [{"nome": "Pizza", "preco": 30}]
   }
   assert validar_pedido(pedido) is False
   