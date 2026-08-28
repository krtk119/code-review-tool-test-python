TAX_RATES = {"CA": 0.0725, "NY": 0.04, "TX": 0.0625}


def get_order_total(order):
    rate = TAX_RATES.get(order["state"], 0)
    tax = order["subtotal"] * rate
    return order["subtotal"] + tax


def get_order_receipt_line(order):
    rate = TAX_RATES.get(order["state"], 0)
    tax = order["subtotal"] * rate
    total = order["subtotal"] + tax
    return f"Subtotal: {order['subtotal']}, Tax: {tax}, Total: {total}"


def is_order_over_free_shipping_threshold(order):
    rate = TAX_RATES.get(order["state"], 0)
    tax = order["subtotal"] * rate
    total = order["subtotal"] + tax
    return total > 50
