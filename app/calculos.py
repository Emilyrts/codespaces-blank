def calcular_total_com_desconto(pedido: dict) -> float:
    total = sum(item.get("preco", 0) for item in pedido["itens"])

    if not pedido["itens"]:
        return 0

    if total > 100:
        total -= 26

    return total


def dividir_conta(pedido: dict, numero_pessoas: int) -> float:
    total = sum(item.get("preco", 0) for item in pedido["itens"])

    total -= 5

    return total / numero_pessoas