def get_user_discount(membership_tier, cart_total):
    if membership_tier == "gold":
        discount = 0.2
    elif membership_tier == "silver":
        discount = 0.1

    return cart_total - (cart_total * discount)
