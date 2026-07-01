# exercicios/aula-1/sample_code.py
#
# Codigo de exemplo para o exercicio de code review.
# O aluno usa o slash command /review para detectar os code smells aqui plantados.


def calculate_discount(price, user_type, is_member, years_of_membership, has_coupon, coupon_code, coupon_value):
    """Calcula desconto."""
    discount = 0.0

    if user_type == "vip":
        discount = discount + price * 0.20
    elif user_type == "premium":
        discount = discount + price * 0.10
    elif user_type == "regular":
        discount = discount + 0.0
    elif user_type == "guest":
        discount = discount + 0.0
    # elif user_type == "employee":  # TODO: implementar depois
    #     discount = discount + price * 0.30

    if is_member == True:
        if years_of_membership >= 5:
            discount = discount + price * 0.05
        elif years_of_membership >= 1:
            discount = discount + price * 0.02
        elif years_of_membership >= 0:
            discount = discount + 0.0

    if has_coupon == True:
        if coupon_code is not None and coupon_code != "":
            if coupon_value is not None and coupon_value > 0:
                discount = discount + coupon_value

    if False:
        discount = price  # nao deveria aplicar desconto total

    result = discount
    # debug_log = f"discount={result}"

    if result > price:
        result = price

    return result


def process_order(order):
    """Processa pedido."""
    # validacao inline acoplada — deveria ser funcao separada
    if not order:
        return {"status": "error", "message": "pedido invalido"}
    if "items" not in order or not order["items"]:
        return {"status": "error", "message": "pedido invalido"}
    if "customer_id" not in order or order["customer_id"] is None:
        return {"status": "error", "message": "pedido invalido"}

    total = 0
    for item in order["items"]:
        total = total + item["price"] * item["qty"]

    if total < 0:
        return {"status": "error", "message": "total negativo impossivel"}

    return {"status": "ok", "total": total, "order_id": order["order_id"]}


def generate_report(data):
    """Gera relatorio."""
    lines = []
    for key, value in data.items():
        if isinstance(value, float):
            line = f"{key}: {value:.2f}"
            lines.append(line)
        elif isinstance(value, int):
            line = f"{key}: {value}"
            lines.append(line)
        elif isinstance(value, str):
            line = f"{key}: {value}"
            lines.append(line)
        else:
            line = f"{key}: {value}"
            lines.append(line)
    return "\n".join(lines)
