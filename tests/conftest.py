import pytest

@pytest.fixture
def pedido_vazio():
   return {
       "endereco_entrega": "Rua A",
       "itens": []
   }


@pytest.fixture
def pedido_simples():
   return {
       "endereco_entrega": "Rua B",
       "itens": [
           {"nome": "Lanche", "preco": 20.0},
           {"nome": "Suco", "preco": 20.0}
       ]
   }


@pytest.fixture
def pedido_premium():
   return {
       "endereco_entrega": "Rua C",
       "itens": [
           {"nome": "Pizza", "preco": 60.0},
           {"nome": "Vinho", "preco": 65.0}
       ]
   }


@pytest.fixture
def arquivo_log_temporario():
   arquivo = open("log_teste.txt", "w")
   yield arquivo
   arquivo.close()