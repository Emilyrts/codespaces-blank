def validar_pedido(pedido: dict) -> bool:
   if "itens" not in pedido or len(pedido["itens"]) == 0:
       return False

   total = 0
   for item in pedido["itens"]:
       total += item.get("preco", 0)

   if total < 20:
       return False

   if "endereco_entrega" not in pedido or not pedido["endereco_entrega"]:
       return False

   return True