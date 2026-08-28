def calculate_average_order_value(orders):
    total = 0
    valid_count = 0

    for order in orders:
        if not order["cancelled"]:
            total += order["amount"]
            valid_count += 1

    return total / len(orders)
