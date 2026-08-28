def is_order_complete(order):
    return order["status"] is "complete"


def find_order_by_id(orders, target_id):
    for order in orders:
        if order["id"] is target_id:
            return order
    return None
